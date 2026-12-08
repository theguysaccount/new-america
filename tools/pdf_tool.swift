import Foundation
import PDFKit
import AppKit

let args = CommandLine.arguments
guard args.count >= 2 else {
    fputs("Usage:\n  pdf_tool.swift merge <out.pdf> <in1.pdf> [in2.pdf ...]\n  pdf_tool.swift render <in.pdf> <out_dir> [scale]\n  pdf_tool.swift info <in.pdf>\n", stderr)
    exit(1)
}

let cmd = args[1]

if cmd == "merge" {
    guard args.count >= 4 else {
        fputs("merge requires output path and at least one input PDF\n", stderr)
        exit(1)
    }
    let outPath = args[2]
    let outDoc = PDFDocument()
    var pageIdx = 0
    for inPath in args[3...] {
        guard let doc = PDFDocument(url: URL(fileURLWithPath: inPath)) else {
            fputs("Failed to open PDF: \(inPath)\n", stderr)
            exit(1)
        }
        for i in 0..<doc.pageCount {
            if let page = doc.page(at: i) {
                outDoc.insert(page, at: pageIdx)
                pageIdx += 1
            }
        }
    }
    if !outDoc.write(to: URL(fileURLWithPath: outPath)) {
        fputs("Failed to write merged PDF: \(outPath)\n", stderr)
        exit(1)
    }
    print("Merged \(pageIdx) pages -> \(outPath)")
} else if cmd == "render" {
    guard args.count >= 4 else {
        fputs("render requires input PDF and output dir\n", stderr)
        exit(1)
    }
    let inPath = args[2]
    let outDir = args[3]
    let scale: CGFloat = args.count >= 5 ? CGFloat(Double(args[4]) ?? 1.5) : 1.5
    guard let doc = PDFDocument(url: URL(fileURLWithPath: inPath)) else {
        fputs("Failed to open PDF: \(inPath)\n", stderr)
        exit(1)
    }
    try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
    let baseName = URL(fileURLWithPath: inPath).deletingPathExtension().lastPathComponent
    for i in 0..<doc.pageCount {
        guard let page = doc.page(at: i) else { continue }
        let bounds = page.bounds(for: .mediaBox)
        let width = Int(bounds.width * scale)
        let height = Int(bounds.height * scale)
        guard let rep = NSBitmapImageRep(
            bitmapDataPlanes: nil,
            pixelsWide: width,
            pixelsHigh: height,
            bitsPerSample: 8,
            samplesPerPixel: 4,
            hasAlpha: true,
            isPlanar: false,
            colorSpaceName: .deviceRGB,
            bytesPerRow: 0,
            bitsPerPixel: 0
        ) else { continue }
        NSGraphicsContext.saveGraphicsState()
        if let ctx = NSGraphicsContext(bitmapImageRep: rep) {
            NSGraphicsContext.current = ctx
            ctx.cgContext.setFillColor(NSColor.white.cgColor)
            ctx.cgContext.fill(CGRect(x: 0, y: 0, width: width, height: height))
            ctx.cgContext.scaleBy(x: scale, y: scale)
            page.draw(with: .mediaBox, to: ctx.cgContext)
        }
        NSGraphicsContext.restoreGraphicsState()
        if let png = rep.representation(using: .png, properties: [:]) {
            let outFile = "\(outDir)/\(baseName)-p\(String(format: "%02d", i + 1)).png"
            try png.write(to: URL(fileURLWithPath: outFile))
        }
    }
    print("Rendered \(doc.pageCount) pages from \(baseName)")
} else if cmd == "info" {
    for inPath in args[2...] {
        guard let doc = PDFDocument(url: URL(fileURLWithPath: inPath)) else {
            print("ERR \(inPath)")
            continue
        }
        print("\(URL(fileURLWithPath: inPath).lastPathComponent): \(doc.pageCount) pages")
    }
} else {
    fputs("Unknown command: \(cmd)\n", stderr)
    exit(1)
}
