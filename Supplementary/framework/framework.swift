import AppKit
import PDFKit
// Rebuild on macOS with swift framework.swift path/to/framework.pdf
let url=URL(fileURLWithPath:CommandLine.arguments[1])
var box=CGRect(x:0,y:0,width:960,height:390)
let c=CGContext(url as CFURL,mediaBox:&box,nil)!
c.beginPDFPage(nil)
NSGraphicsContext.current=NSGraphicsContext(cgContext:c,flipped:false)
func color(_ v:Int)->NSColor{NSColor(srgbRed:CGFloat(v>>16)/255,green:CGFloat((v>>8)&255)/255,blue:CGFloat(v&255)/255,alpha:1)}
let ink=color(0x152F45),signal=color(0x006D70),lo=color(0xAB481C),pale=color(0xE7F5F2),warm=color(0xFFF1E4),edge=color(0xB8CDD1),gray=color(0x475D70),white=NSColor.white
func label(_ x:CGFloat,_ y:CGFloat,_ s:String,_ z:CGFloat=19,_ col:NSColor=ink,_ b:Bool=false){
 let f=NSFont.systemFont(ofSize:z,weight:b ? .semibold : .regular)
 let attrs:[NSAttributedString.Key:Any]=[.font:f,.foregroundColor:col]
 let size=(s as NSString).size(withAttributes:attrs)
 (s as NSString).draw(at:CGPoint(x:x-size.width/2,y:y-size.height/2),withAttributes:attrs)
}
func path(_ pts:[(CGFloat,CGFloat)],_ col:NSColor=ink,_ width:CGFloat=2,_ dash:Bool=false,_ arrow:Bool=false){
 c.saveGState();c.setLineWidth(width);c.setStrokeColor(col.cgColor);c.setLineJoin(.round)
 if dash{c.setLineDash(phase:0,lengths:[7,5])}
 c.beginPath();for (i,p) in pts.enumerated(){let u=CGPoint(x:p.0,y:p.1);if i==0{c.move(to:u)}else{c.addLine(to:u)}};c.strokePath()
 if arrow{let p=pts.last!,q=pts[pts.count-2];let a=atan2(p.1-q.1,p.0-q.0);c.move(to:.init(x:p.0,y:p.1));for t in [a+0.4,a-0.4]{c.addLine(to:.init(x:p.0-12*cos(t),y:p.1-12*sin(t)))};c.closePath();c.setFillColor(col.cgColor);c.fillPath()};c.restoreGState()
}
func rect(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ fill:NSColor,_ stroke:NSColor,_ r:CGFloat=8){
 c.addPath(CGPath(roundedRect:CGRect(x:x,y:y,width:w,height:h),cornerWidth:r,cornerHeight:r,transform:nil));c.setFillColor(fill.cgColor);c.setStrokeColor(stroke.cgColor);c.setLineWidth(1.6);c.drawPath(using:.fillStroke)
}
func disc(_ x:CGFloat,_ y:CGFloat,_ radius:CGFloat,_ fill:NSColor,_ stroke:NSColor){
 c.setFillColor(fill.cgColor);c.setStrokeColor(stroke.cgColor);c.setLineWidth(2);c.addEllipse(in:CGRect(x:x-radius,y:y-radius,width:2*radius,height:2*radius));c.drawPath(using:.fillStroke)
}
c.setFillColor(white.cgColor);c.fill(box)
for (x,s) in [(CGFloat(99),"A   Optical input"),(CGFloat(437),"B   Balanced homodyne receiver"),(CGFloat(833),"C   Binary decision")]{label(x,369,s,21,ink,true)}
path([(7,346),(950,346)],edge,1.5)
rect(9,158,180,142,pale,signal)
label(99,273,"Unknown state",19,signal,true)
label(99,230,"|u⟩  or  |v⟩",29,ink,true)
label(99,188,"Equal priors",18,gray)
label(99,126,"⟨u|v⟩ = 0",21)
label(99,98,"D Fock levels",18,gray)
path([(189,226),(264,226)],signal,3,false,true)
label(225,251,"Copy",17,signal)
rect(265,203,52,46,pale,signal,4);label(291,227,"η",26,signal,true)
label(291,177,"Optical loss",18,signal)
path([(317,226),(407,226)],signal,3,false,true)
path([(429,131),(429,204)],lo,3,false,true)
rect(407,204,44,44,white,ink,1);path([(408,205),(450,247)],ink,3)
label(373,269,"50:50",18,ink,true)
path([(429,248),(429,298)],signal,3,false,true)
path([(451,226),(525,226)],signal,3,false,true)
rect(405,299,48,33,ink,ink,4);label(429,316,"D+",18,white,true)
rect(526,209,48,34,ink,ink,4);label(550,226,"D−",18,white,true)
path([(453,316),(643,316),(643,294)],ink,2,false,true)
path([(574,226),(643,226),(643,250)],ink,2,false,true)
disc(643,272,22,white,ink);label(643,275,"−",28,ink,true)
label(638,190,"Photocurrent",17,gray)
label(638,169,"difference",17,gray)
path([(665,272),(746,272)],ink,2.5,false,true)
label(705,297,"x",22,ink,true)
rect(747,216,201,110,color(0xEDF3F9),ink)
label(847,301,"N observations",19,ink,true)
label(847,271,"(θ, x) per copy",18)
label(847,240,"Likelihood ratio",18)
path([(847,216),(847,172)],ink,2.4,false,true)
rect(757,109,180,62,ink,ink);label(847,141,"Decide u or v",21,white,true)
rect(310,62,238,68,warm,lo)
label(429,109,"Local oscillator",19,lo,true)
label(429,82,"Phase θ + ξ",19,lo)
rect(199,62,84,68,white,lo)
label(241,105,"θ ∈ Θ",19,lo,true);label(241,80,"K phases",16,lo)
path([(283,96),(310,96)],lo,2.4,false,true)
label(632,95,"ξ: phase jitter",17,lo)
path([(770,216),(726,181),(726,23),(241,23),(241,62)],gray,1.8,true,true)
rect(283,9,401,29,white,white,0)
label(485,24,"Optional feedback selects the next phase",17,gray)
c.endPDFPage();c.closePDF()
let src=PDFDocument(url:url)!
let im=src.page(at:0)!.thumbnail(of:NSSize(width:960,height:390),for:.mediaBox)
try! NSBitmapImageRep(data:im.tiffRepresentation!)!.representation(using:.png,properties:[:])!.write(to:url.deletingPathExtension().appendingPathExtension("png"))
