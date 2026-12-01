// Páginas de um PDF em PNG em tons de cinzento, a N pontos por polegada: paginas ficheiro.pdf pasta [dpi]
import PDFKit
import AppKit
let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
let out = CommandLine.arguments[2]
let dpi = CGFloat(Double(CommandLine.arguments.count > 3 ? CommandLine.arguments[3] : "300") ?? 300)
for i in 0..<doc.pageCount {
    let page = doc.page(at: i)!
    let b = page.bounds(for: .mediaBox)
    let img = page.thumbnail(of: CGSize(width: b.width * dpi / 72, height: b.height * dpi / 72), for: .mediaBox)
    let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: String(format: "%@/%03d.png", out, i + 1)))
}
