const {chromium}=require('playwright');
(async()=>{const [,,inp,out]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+inp,{waitUntil:'load'});
await p.pdf({path:out,format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="font-size:7px;width:100%;text-align:center;color:#777;font-family:Carlito">Research &amp; Publication Ethics · Model answers · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',margin:{top:'16mm',bottom:'16mm',left:'15mm',right:'15mm'}});await b.close();})();
