import streamlit as st
from src.visualizer import PDFVisualizer
from streamlit_pdf_viewer import pdf_viewer
from src.pdf_processor import PDFProcessor
from src.utils import (save_uploaded_file, generate_output_filename, 
                      save_json_output, get_recent_files, ensure_directories)



st.set_page_config(
        page_title="PDF Marker",
        page_icon="[]",
        layout="wide"
    )
st.title("PDF Marker")
st.markdown("Upload a  PDF to extract text and mark with square")
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf", key="file_uploader")
cols = st.columns(2)
saved_path = ''
with cols[0].container(border=True, height="stretch"):
     st.subheader("🎨 Original File")
     if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        saved_path = save_uploaded_file(uploaded_file)

        pdf_viewer(
                    bytes_data,
                        width=700,
                        height=1000,
                        zoom_level=1,                    # 120% zoom
                        viewer_align="center",             # Center alignment
                        show_page_separator=True           # Show separators between pages
        )

with cols[1].container(border=True, height="stretch"):
     st.subheader("🎨 Marker File")
     processor = PDFProcessor()
     output_path = generate_output_filename(saved_path, "extracted")
     visualizer = PDFVisualizer()
     results = processor.extract_with_pymupdf(saved_path)
     viz_image = visualizer.create_visualization_report(saved_path, results)
     viz_output = output_path.replace('.json', '_visualized.pdf')
     dx = visualizer.draw_bounding_boxes(saved_path, results, viz_output)
     pdf_viewer(
                    viz_output,
                        width=700,
                        height=1000,
                        zoom_level=1,                    # 120% zoom
                        viewer_align="center",             # Center alignment
                        show_page_separator=True           # Show separators between pages
        )
        
    






""
""

"""
## Compare different years
"""
