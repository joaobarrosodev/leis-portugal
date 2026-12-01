// Texto de um PDF com o PDFKit do macOS; as páginas sem camada de texto (digitalizações)
// passam por OCR com o Vision. Usado por `leis_portugal.sources.pdftext` quando o pypdf
// não está instalado.
//
// Compilar:  swiftc -O scripts/pdftext.swift -o .cache/pdftext
// Usar:      LEIS_PORTUGAL_PDFTEXT=.cache/pdftext leis-portugal collect cnpd ...
//            (`pdftext ficheiro.pdf --sem-ocr` não tenta o OCR; com LEIS_PORTUGAL_OCR=0)
//
// Saída: a 1.ª linha é "%%PAGINAS <total> <por OCR> <sem texto>"; depois, o texto das
// páginas, separadas por \f.
//
// Com `--caixas`, faz OCR de todas as páginas e escreve uma linha por linha reconhecida,
// "pagina\tx0\ty0\tx1\ty1\ttexto", com as coordenadas entre 0 e 1 e o y a contar do topo
// (para pôr as colunas por ordem: `leis_portugal.sources.dre.ocr`). Com `--sem-correcao`, o
// Vision não corrige as palavras pelo dicionário (a correção troca números e siglas).
import Foundation
import PDFKit
import Vision

// Uma linha reconhecida (texto e caixa normalizada à página, origem em baixo à esquerda).
struct Recognized {
    let text: String
    let box: CGRect
}

func run(_ cg: CGImage, region: CGRect? = nil) -> [Recognized] {
    // Numa região, lê-se só o recorte da imagem (muito mais rápido do que a página inteira com regionOfInterest).
    var image = cg
    if let region = region {
        let width = CGFloat(cg.width), height = CGFloat(cg.height)
        let crop = CGRect(x: region.minX * width, y: (1 - region.maxY) * height, width: region.width * width, height: region.height * height).integral
        guard let cropped = cg.cropping(to: crop) else { return [] }
        image = cropped
    }
    let request = VNRecognizeTextRequest()
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = !CommandLine.arguments.contains("--sem-correcao")
    request.recognitionLanguages = ["pt-PT", "pt-BR"]
    let start = Date()
    try? VNImageRequestHandler(cgImage: image, options: [:]).perform([request])
    let results = request.results
    if CommandLine.arguments.contains("--tempos"), Date().timeIntervalSince(start) > 3 {
        let what = region.map { String(format: "recorte x=%.3f y=%.3f l=%.3f a=%.3f", $0.minX, $0.minY, $0.width, $0.height) } ?? "página"
        FileHandle.standardError.write(String(format: "  lento: %@, %dx%d px, %.1f s\n", what, image.width, image.height, Date().timeIntervalSince(start)).data(using: .utf8)!)
    }
    // As caixas vêm relativas à região de interesse; passam a relativas à página.
    let frame = region ?? CGRect(x: 0, y: 0, width: 1, height: 1)
    return (results ?? []).compactMap { observation in
        guard let text = observation.topCandidates(1).first?.string else { return nil }
        let inner = observation.boundingBox
        let box = CGRect(x: frame.minX + inner.minX * frame.width, y: frame.minY + inner.minY * frame.height,
                         width: inner.width * frame.width, height: inner.height * frame.height)
        return Recognized(text: text, box: box)
    }
}

// Quanto da altura de `a` fica na mesma faixa horizontal que `b`, se as duas se sobrepõem na horizontal.
func overlap(_ a: CGRect, _ b: CGRect) -> CGFloat {
    guard a.maxX > b.minX, b.maxX > a.minX, a.height > 0 else { return 0 }
    return max(0, min(a.maxY, b.maxY) - max(a.minY, b.minY)) / a.height
}

func recognize(_ page: PDFPage) -> [Recognized] {
    let bounds = page.bounds(for: .mediaBox)
    let scale = CGFloat(Double(CommandLine.arguments.first { $0.hasPrefix("--escala=") }?.dropFirst(9) ?? "") ?? 2.5)
    let size = CGSize(width: bounds.width * scale, height: bounds.height * scale)
    let image = page.thumbnail(of: size, for: .mediaBox)
    guard let tiff = image.tiffRepresentation, let bitmap = NSBitmapImageRep(data: tiff), let cg = bitmap.cgImage else { return [] }
    let first = run(cg)
    let heights = first.map { $0.box.height }.sorted()
    let median = heights.isEmpty ? 0 : heights[heights.count / 2]
    guard median > 0 else { return first }
    // 1. O Vision junta às vezes três ou quatro linhas numa só caixa, e o texto sai trocado. Essas caixas
    //    (mais de 1,8 vezes a altura mediana) voltam a ler-se sozinhas, com a região de interesse; das
    //    linhas que saem, ficam as que não repetem uma linha que já lá estava.
    var result: [Recognized] = []
    let normal = first.filter { $0.box.height <= 1.8 * median }
    var tall = 0
    for line in first {
        // No máximo 40 por página: nos mapas e quadros as caixas altas não acabam.
        if line.box.height > 1.8 * median, tall < 40 {
            tall += 1
            let region = line.box.insetBy(dx: -0.005, dy: -0.002).intersection(CGRect(x: 0, y: 0, width: 1, height: 1))
            let parts = run(cg, region: region).filter { part in !normal.contains { overlap(part.box, $0.box) > 0.5 } }
            if parts.count > 1 {
                result.append(contentsOf: parts)
                continue
            }
        }
        result.append(line)
    }
    // 2. O Vision deixa cair linhas curtas sozinhas (a última de um parágrafo: «Marrocos.»). Em cada
    //    coluna, os intervalos onde cabe uma linha voltam a ler-se com a região de interesse.
    var added: [Recognized] = []
    var rereads = 0
    for (low, high) in [(CGFloat(0), CGFloat(0.5)), (CGFloat(0.5), CGFloat(1))] {
        let column = result.filter { $0.box.width < 0.6 && $0.box.midX >= low && $0.box.midX < high }.sorted { $0.box.maxY > $1.box.maxY }
        guard let left = column.map({ $0.box.minX }).min(), let right = column.map({ $0.box.maxX }).max() else { continue }
        for (upper, lower) in zip(column, column.dropFirst()) {
            // As caixas são mais altas do que o espaço entre linhas: um intervalo de 0,4 da altura já pode
            // esconder uma linha. A região apanha meia linha de cada lado; as linhas repetidas saem a seguir.
            let gap = upper.box.minY - lower.box.maxY
            // No máximo 40 por página: nos quadros há intervalos por todo o lado.
            guard gap > 0.4 * median, gap < 6 * median, rereads < 40 else { continue }
            rereads += 1
            let region = CGRect(x: left, y: lower.box.maxY, width: right - left, height: gap).insetBy(dx: -0.003, dy: -0.5 * median)
                .intersection(CGRect(x: 0, y: 0, width: 1, height: 1))
            for part in run(cg, region: region) where !(result + added).contains(where: { overlap(part.box, $0.box) > 0.5 }) {
                added.append(part)
            }
        }
    }
    return result + added
}

func ocr(_ page: PDFPage) -> String {
    return recognize(page).map { $0.text }.joined(separator: "\n")
}

let args = CommandLine.arguments
guard args.count > 1, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    FileHandle.standardError.write("PDF ilegível\n".data(using: .utf8)!)
    exit(2)
}
if args.contains("--caixas") {
    let only = Int(args.first { $0.hasPrefix("--pagina=") }?.dropFirst(9) ?? "")
    for index in 0..<doc.pageCount where only == nil || only == index + 1 {
        guard let page = doc.page(at: index) else { continue }
        let start = Date()
        let lines = recognize(page)
        if args.contains("--tempos") {
            FileHandle.standardError.write(String(format: "página %d: %.1f s, %d linhas\n", index + 1, Date().timeIntervalSince(start), lines.count).data(using: .utf8)!)
        }
        for line in lines {
            let box = line.box
            let head = String(format: "%d\t%.4f\t%.4f\t%.4f\t%.4f\t", index + 1, box.minX, 1 - box.maxY, box.maxX, 1 - box.minY)
            print(head + line.text.replacingOccurrences(of: "\t", with: " "))
        }
    }
    exit(0)
}
let useOcr = !args.contains("--sem-ocr")
var pages: [String] = []
var ocrPages = 0
var emptyPages = 0
for index in 0..<doc.pageCount {
    guard let page = doc.page(at: index) else { continue }
    let text = (page.string ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
    if text.count >= 20 {
        pages.append(text)
    } else {
        let recognized = useOcr ? ocr(page) : ""
        if recognized.isEmpty { emptyPages += 1 } else { ocrPages += 1 }
        pages.append(recognized.isEmpty ? text : recognized)
    }
}
print("%%PAGINAS \(doc.pageCount) \(ocrPages) \(emptyPages)")
print(pages.joined(separator: "\n\u{0C}\n"))
