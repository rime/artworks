#!/usr/bin/env python3

import pymupdf  # PyMuPDF: pip install pymupdf

def generate_rounded_variant(svg_output_path, pdf_output_path, radius):
    # 「ㄓ」字的向量子路徑
    zh_path_d = (
        "M0 0C1.223-.01 2.786-.185 4.122-.277L3.981-1.899"
        "C.485-1.547-2.294-1.606-5.79-1.899L-5.878-.284"
        "C-4.539-.208-2.941-.008-1.714 .003L-1.731 1.401"
        "C-5.496 1.537-6.524 3.392-6.227 7.576L-4.55 7.489"
        "C-4.696 4.315-4.309 3.045-1.687 2.931L-1.746 8.145"
        "H-.091L-.046 2.947C2.623 3.044 2.915 4.303 2.769 7.489"
        "L4.437 7.576C4.734 3.064 3.652 1.547 .002 1.416Z"
    )

    # 定義外框邊界坐標
    left = -11.895
    right = 10.105
    bottom = -4.756
    top = 11.231

    r = min(radius, (right - left) / 2.0, (top - bottom) / 2.0)

    # 修正：因變換矩陣含 Y 軸鏡像翻轉，sweep-flag 設為 0 方為外凸圓角
    outer_box_d = (
        f"M {left + r} {top} "
        f"H {right - r} "
        f"A {r} {r} 0 0 0 {right} {top - r} "
        f"V {bottom + r} "
        f"A {r} {r} 0 0 0 {right - r} {bottom} "
        f"H {left + r} "
        f"A {r} {r} 0 0 0 {left} {bottom + r} "
        f"V {top - r} "
        f"A {r} {r} 0 0 0 {left + r} {top} Z"
    )

    # 拼接複合路徑並設定 evenodd
    compound_d = f"{zh_path_d} {outer_box_d}"

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="22" height="16" viewBox="0 0 22 16">
  <path fill="#000000" fill-rule="evenodd" transform="matrix(1,0,0,-1,11.8947,11.2311)" d="{compound_d}" />
</svg>"""

    with open(svg_output_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    # 輸出向量 PDF
    svg_doc = pymupdf.open("svg", svg_content.encode("utf-8"))
    pdf_bytes = svg_doc.convert_to_pdf()
    with open(pdf_output_path, "wb") as f:
        f.write(pdf_bytes)

    print(f"已修正完成：\n  SVG: {svg_output_path}\n  PDF: {pdf_output_path}")

if __name__ == "__main__":
    generate_rounded_variant("zh-key.svg", "zh-key.pdf", radius=4.5)
