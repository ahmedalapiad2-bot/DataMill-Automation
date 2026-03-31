from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Ahmed - Software Engineer & Data Specialist', 0, 1, 'C')
        self.set_font('Arial', '', 10)
        self.cell(0, 5, 'Location: Qalyubia, Egypt | Contact: 01550534011', 0, 1, 'C')
        self.ln(10)

    def section_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 8, title, 0, 1, 'L', fill=True)
        self.ln(4)

    def project_item(self, name, tech, desc):
        self.set_font('Arial', 'B', 11)
        self.cell(0, 6, f"Project: {name}", 0, 1)
        self.set_font('Arial', 'I', 10)
        self.cell(0, 6, f"Technologies: {tech}", 0, 1)
        self.set_font('Arial', '', 10)
        self.multi_cell(0, 5, desc)
        self.ln(4)

pdf = PDF()
pdf.add_page()

# Summary
pdf.section_title('Professional Summary')
pdf.set_font('Arial', '', 10)
pdf.multi_cell(0, 5, "Software Engineer and MIS specialist at HIMS Katameya. Expert in Python, SQL, and automation. Experienced in building AI-driven solutions and high-scale data cleaning.")

# Projects
pdf.section_title('Key Projects')
pdf.project_item('WhatsApp GPT-Bot', 'Python, UltraMsg API, Webhooks', 'Developed an intelligent messaging system for real-time automated responses.')
pdf.project_item('RFP Management Tool', 'NestJS, PostgreSQL, Prisma, React', 'Full-stack platform for technical proposal management (Topcoder Challenge).')
pdf.project_item('DataMill (Big Data Processing)', 'Python, Pandas', 'Automated cleaning of massive datasets, processing billions of rows into structured reports.')

pdf.output('Ahmed_Software_Engineer_CV.pdf')
