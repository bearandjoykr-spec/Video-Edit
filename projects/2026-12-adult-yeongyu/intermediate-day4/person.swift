// Apple's on-device cut-out. stdin: 1920x1080 bgra frames; stdout: rgb24 frames, R = person segmentation (soft), G = foreground instance (whole, also blurred hands), B = 0
import Vision
import CoreImage
import Foundation
let W = 1920, H = 1080, ctx = CIContext(options: [.workingColorSpace: NSNull(), .outputColorSpace: NSNull(), .cacheIntermediates: false])
var buf: CVPixelBuffer!
CVPixelBufferCreate(nil, W, H, kCVPixelFormatType_32BGRA, [kCVPixelBufferIOSurfacePropertiesKey: [:]] as CFDictionary, &buf)
CVBufferSetAttachment(buf, kCVImageBufferColorPrimariesKey, kCVImageBufferColorPrimaries_ITU_R_709_2, .shouldPropagate)
func gray(_ p: CVPixelBuffer?) -> [UInt8] {
    var o = [UInt8](repeating: 0, count: W * H); guard let p = p else { return o }
    let w = CVPixelBufferGetWidth(p), h = CVPixelBufferGetHeight(p); var i = CIImage(cvPixelBuffer: p, options: [.colorSpace: NSNull()])
    if w != W || h != H { i = i.clampedToExtent().samplingLinear().transformed(by: CGAffineTransform(scaleX: CGFloat(W) / CGFloat(w), y: CGFloat(H) / CGFloat(h))) }
    ctx.render(i, toBitmap: &o, rowBytes: W, bounds: CGRect(x: 0, y: 0, width: W, height: H), format: .R8, colorSpace: nil); return o
}
while true {
    CVPixelBufferLockBaseAddress(buf, []); let b = CVPixelBufferGetBaseAddress(buf)!, s = CVPixelBufferGetBytesPerRow(buf); var n = 1
    for y in 0..<H where n == 1 { n = fread(b + y * s, W * 4, 1, stdin) }
    CVPixelBufferUnlockBaseAddress(buf, []); if n != 1 { break }
    autoreleasepool {
        let h = VNImageRequestHandler(cvPixelBuffer: buf), r = VNGeneratePersonSegmentationRequest(), g = VNGenerateForegroundInstanceMaskRequest()
        r.qualityLevel = .accurate; r.outputPixelFormat = kCVPixelFormatType_OneComponent8; try! h.perform([r, g])
        var m: CVPixelBuffer?; if let o = g.results?.first { m = try? o.generateScaledMaskForImage(forInstances: o.allInstances, from: h) }
        let p = gray(r.results?.first?.pixelBuffer), f = gray(m); var out = [UInt8](repeating: 0, count: W * H * 3)
        for i in 0..<W * H { out[i * 3] = p[i]; out[i * 3 + 1] = f[i] }
        fwrite(out, out.count, 1, stdout)
    }
}
