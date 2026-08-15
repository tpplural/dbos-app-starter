from fpdf import FPDF


class DorosliPDF(FPDF):
    def __init__(self, title, prowadzacy, date):
        super().__init__()
        self.title = title
        self.date = date
        self.prowadzacy = prowadzacy

    def header(self):
        self.image('kolektyw2.png', 10, 3, 33)
        self.set_font('DejaVu', '', 8)
        self.set_xy(10, 10)
        header_text = """Lista obecności na zajęciach stowarzyszenia Kolektyw Pomysłów\nw ramach zadania publicznego\nCENTRA AKTYWNOŚCI LOKALNEJ WE WROCŁAWIU"""
        self.multi_cell(0, 6, header_text, 0, align='C')
        self.image('cal.png', 160, 1, 33)
        self.ln(10)
        self.set_font('DejaVu', '', 16)
        self.cell(0, 10, "Zajęcia: " + str(self.title), ln=True, align='L')
        self.set_font('DejaVu', '', 12)
        self.cell(0, 7, "Prowadzący: " + str(self.prowadzacy), ln=True, align='L')
        self.cell(0, 7, "Data: " + str(self.date), ln=True, align='L')
        self.ln(5)

    def footer(self):
        self.set_xy(5, -19)
        self.image('wroclaw_footer.png', w=50)
        self.set_y(-20)
        self.set_font('DejaVu', '', 8)
        footer_text = """Projekt „CENTRA AKTYWNOŚCI LOKALNEJ WE WROCŁAWIU"\nwspółfinansowany jest ze środków Gminy Wrocław, www.wroclaw.pl"""
        regulamin_text = """Udział w zajęciach oznacza zgodę na regulamin CAL:https://suwalska11.pl/wp-content/uploads/2024/10/regulamin_zajec-1.pdf"""
        self.multi_cell(0, 5, footer_text, align='C')
        self.set_font('DejaVu', '', 5)
        self.ln(3)
        self.multi_cell(0, 5, regulamin_text, align='R')


class DzieciPDF(FPDF):
    def __init__(self, title, prowadzacy, date):
        super().__init__()
        self.title = title
        self.date = date
        self.prowadzacy = prowadzacy

    def header(self):
        self.image('kolektyw2.png', 10, 3, 33)
        self.set_font('DejaVu', '', 8)
        self.set_xy(10, 10)
        header_text = """Lista obecności na zajęciach stowarzyszenia Kolektyw Pomysłów\nw ramach zadania publicznego\nCENTRA AKTYWNOŚCI LOKALNEJ WE WROCŁAWIU"""
        self.multi_cell(0, 6, header_text, 0, align='C')
        self.image('cal.png', 160, 1, 33)
        self.ln(10)
        self.set_font('DejaVu', '', 16)
        self.cell(0, 10, "Zajęcia: " + str(self.title), ln=True, align='L')
        self.set_font('DejaVu', '', 12)
        self.cell(0, 7, "Prowadzący: " + str(self.prowadzacy), ln=True, align='L')
        self.cell(0, 7, "Data: " + str(self.date), ln=True, align='L')
        self.ln(5)

    def footer(self):
        self.set_xy(5, -19)
        self.image('wroclaw_footer.png', w=50)
        self.set_y(-20)
        self.set_font('DejaVu', '', 8)
        footer_text = """Projekt „CENTRA AKTYWNOŚCI LOKALNEJ WE WROCŁAWIU"\nwspółfinansowany jest ze środków Gminy Wrocław, www.wroclaw.pl"""
        regulamin_text = """Udział w zajęciach oznacza zgodę na regulamin CAL:https://suwalska11.pl/wp-content/uploads/2024/10/regulamin_zajec-1.pdf"""
        self.multi_cell(0, 5, footer_text, align='C')
        self.set_font('DejaVu', '', 5)
        self.ln(3)
        self.multi_cell(0, 5, regulamin_text, align='R')

class ListaGosciPDF(FPDF):
    def __init__(self, year):
        super().__init__()
        self.year = year

    def header(self):
        self.image('kolektyw2.png', 10, 3, 33)
        self.set_font('DejaVu', '', 8)
        self.set_xy(10, 10)
        header_text = """Lista gości Centrum Aktywności Lokalnej Maślice\nw ramach zadania publicznego\nCENTRA AKTYWNOŚCI LOKALNEJ WE WROCŁAWIU"""
        self.multi_cell(0, 6, header_text, 0, align='C')
        self.image('cal.png', 160, 1, 33)
        self.ln(10)
        self.set_font('DejaVu', '', 16)
        self.cell(0, 10, "Lista gości CAL Maślice w " + str(self.year), ln=True, align='L')
        self.ln(5)

    def footer(self):
        self.set_xy(5, -19)
        self.image('wroclaw_footer.png', w=50)
        self.set_y(-20)
        self.set_font('DejaVu', '', 8)
        footer_text = """Projekt „CENTRA AKTYWNOŚCI LOKALNEJ WE WROCŁAWIU"\nwspółfinansowany jest ze środków Gminy Wrocław, www.wroclaw.pl"""
        regulamin_text = """Udział w zajęciach oznacza zgodę na regulamin CAL:https://suwalska11.pl/wp-content/uploads/2024/10/regulamin_zajec-1.pdf"""
        self.multi_cell(0, 5, footer_text, align='C')
        self.set_font('DejaVu', '', 5)
        self.ln(3)
        self.multi_cell(0, 5, regulamin_text, align='R')

def create_pdf_dorosli(title, prowadzacy, date, multiline_input, filename):
    pdf = DorosliPDF(title, prowadzacy, date)
    pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
    pdf.add_page()
    pdf.set_font("Arial", size=12, style="B")
    column_widths = [10, 90, 15, 15, 15, 15, 15, 15]

    headers = ["L.P.", "Osoba", "....", "....", "....", "....", "....", "...."]
    for header, width in zip(headers, column_widths):
        pdf.cell(width, 10, header, border=1, align='C')
    pdf.ln()

    pdf.set_font('DejaVu', '', 12)
    multiline_input = str(multiline_input)
    lines = multiline_input.split("\n")
    for idx, line in enumerate(lines, start=1):
        pdf.cell(column_widths[0], 10, str(idx), border=1, align='C')
        pdf.cell(column_widths[1], 10, line, border=1, align='L')
        for width in column_widths[2:]:
            pdf.cell(width, 10, "", border=1)
        pdf.ln()

    pdf.output(filename)

def create_pdf_dorosli_jednorazowa(title, prowadzacy, date, multiline_input, filename):
    pdf = DorosliPDF(title, prowadzacy, date)
    pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
    pdf.add_page()
    pdf.set_font("Arial", size=12, style="B")
    column_widths = [10, 90, 60]

    headers = ["L.P.", "Osoba", "Obecnosc"]
    for header, width in zip(headers, column_widths):
        pdf.cell(width, 10, header, border=1, align='C')
    pdf.ln()

    pdf.set_font('DejaVu', '', 12)
    multiline_input = str(multiline_input)
    lines = multiline_input.split("\n")
    for idx, line in enumerate(lines, start=1):
        pdf.cell(column_widths[0], 10, str(idx), border=1, align='C')
        pdf.cell(column_widths[1], 10, line, border=1, align='L')
        for width in column_widths[2:]:
            pdf.cell(width, 10, "", border=1)
        pdf.ln()

    pdf.output(filename)

def create_pdf_lista_gosci(date, filename, starting_number):
    pdf = ListaGosciPDF(date)
    pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
    pdf.add_page()
    #pdf.set_font("Arial", size=12, style="B")
    pdf.set_font('DejaVu', '', 12)
    column_widths = [20, 150]

    headers = ["L.P.","Gość CAL"]
    for header, width in zip(headers, column_widths):
        pdf.cell(width, 10, header, border=1, align='C')
    pdf.ln()

    pdf.set_font('DejaVu', '', 12)

    beginning = int(starting_number)
    for line_no in range (20):
        pdf.cell(column_widths[0], 10, str(line_no+beginning), border=1, align='C')
        pdf.cell(column_widths[1], 10, "", border=1, align='L')
        pdf.ln()
    pdf.output(filename)

