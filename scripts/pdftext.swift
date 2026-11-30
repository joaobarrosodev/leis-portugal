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

func run(_ cg: CGImage, region: CGRect? = nil) -> [VNRecognizedTextObservation] {
    let request = VNRecognizeTextRequest()
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = !CommandLine.arguments.contains("--sem-correcao")
    request.recognitionLanguages = ["pt-PT", "pt-BR"]
    if let region = region { request.regionOfInterest = region }
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    try? handler.perform([request])
    return request.results ?? []
}

func recognize(_ page: PDFPage) -> [Recognized] {
    let bounds = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.5
    let size = CGSize(width: bounds.width * scale, height: bounds.height * scale)
    let image = page.thumbnail(of: size, for: .mediaBox)
    guard let tiff = image.tiffRepresentation, let bitmap = NSBitmapImageRep(data: tiff), let cg = bitmap.cgImage else { return [] }
    let first = run(cg)
    // O Vision junta às vezes três ou quatro linhas numa só caixa, e o texto sai trocado. Essas caixas
    // (mais de 1,8 vezes a altura mediana) voltam a ler-se sozinhas, com a região de interesse.
    let heights = first.map { $0.boundingBox.height }.sorted()
    let median = heights.isEmpty ? 0 : heights[heights.count / 2]
    var result: [Recognized] = []
    for observation in first {
        let box = observation.boundingBox
        if median > 0, box.height > 1.8 * median {
            let region = box.insetBy(dx: -0.005, dy: -0.002).intersection(CGRect(x: 0, y: 0, width: 1, height: 1))
            let parts = run(cg, region: region)
            if parts.count > 1 {
                for part in parts {
                    guard let text = part.topCandidates(1).first?.string else { continue }
                    let inner = part.boundingBox
                    let mapped = CGRect(x: region.minX + inner.minX * region.width, y: region.minY + inner.minY * region.height,
                                        width: inner.width * region.width, height: inner.height * region.height)
                    result.append(Recognized(text: text, box: mapped))
                }
                continue
            }
        }
        if let text = observation.topCandidates(1).first?.string { result.append(Recognized(text: text, box: box)) }
    }
    return result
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
    for index in 0..<doc.pageCount {
        guard let page = doc.page(at: index) else { continue }
        for line in recognize(page) {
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
