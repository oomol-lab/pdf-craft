"use strict";

const { readFileSync } = require("node:fs");
const { createRequire } = require("node:module");
const { join } = require("node:path");

const MAX_SVG_BYTES = 256 * 1024;
const MAX_PDF_BYTES = 512 * 1024;
const MAX_DIMENSION = 4096;

async function render() {
    const { latex, pointSize } = JSON.parse(readFileSync(0, "utf8"));
    if (typeof latex !== "string" || !latex.length || latex.length > 8192 ||
        !(pointSize > 0 && pointSize <= 256)) {
        throw new Error("Invalid formula request");
    }

    const load = createRequire(join(process.argv[2], "package.json"));
    const mathjax = load("@mathjax/src");
    if (mathjax.version !== "4.1.3") {
        throw new Error("Unsupported MathJax version");
    }
    const PDFDocument = load("pdfkit");
    const svgToPdf = load("svg-to-pdfkit");
    await mathjax.init({
        loader: { load: ["input/tex-base", "[tex]/ams", "output/svg"] },
        tex: {
            packages: ["base", "ams"],
            maxBuffer: 16384,
            formatError: (_jax, error) => { throw error; },
        },
        svg: { fontCache: "none", linebreaks: { inline: false } },
    });

    const result = await mathjax.tex2svgPromise(latex, { display: false, em: pointSize, ex: pointSize / 2 });
    const adaptor = mathjax.startup.adaptor;
    const children = adaptor.childNodes(result);
    if (children.length !== 1 || adaptor.kind(children[0]) !== "svg") {
        throw new Error("Expected one SVG formula");
    }
    const svg = children[0];
    const [, top, svgWidth, svgHeight] = adaptor.getAttribute(svg, "viewBox").split(/\s+/).map(Number);
    const scale = pointSize / 1000;
    const width = svgWidth * scale;
    const height = svgHeight * scale;
    const descent = Math.max(0, (top + svgHeight) * scale);
    if (!(width > 0 && width <= MAX_DIMENSION && height > 0 && height <= MAX_DIMENSION && descent <= height)) {
        throw new Error("Invalid formula dimensions");
    }

    // PDFKit expects absolute viewport units. Preserve the SVG viewBox.
    adaptor.setAttribute(svg, "width", String(width));
    adaptor.setAttribute(svg, "height", String(height));
    const markup = adaptor.serializeXML(svg);
    if (Buffer.byteLength(markup) > MAX_SVG_BYTES || markup.includes('data-mml-node="merror"')) {
        throw new Error("Invalid SVG output");
    }
    const pdf = await new Promise((resolve, reject) => {
        const document = new PDFDocument({ size: [width, height], margin: 0 });
        const chunks = [];
        let length = 0;
        document.on("data", (chunk) => {
            length += chunk.length;
            if (length > MAX_PDF_BYTES) {
                document.destroy(new Error("Formula PDF exceeds output limit"));
            } else {
                chunks.push(chunk);
            }
        });
        document.on("end", () => resolve(Buffer.concat(chunks)));
        document.on("error", reject);
        const denyResource = () => { throw new Error("Unexpected SVG resource"); };
        svgToPdf(document, markup, 0, 0, {
            width, height, assumePt: true,
            imageCallback: denyResource,
            documentCallback: denyResource,
            warningCallback: denyResource,
        });
        document.end();
    });
    process.stdout.write(JSON.stringify({ width, height, descent, pdf: pdf.toString("base64") }));
}

render().catch(() => { process.exitCode = 1; });
