import asyncio
from playwright.async_api import async_playwright
from pages.base_page import BasePage
import random
from playwright.sync_api import expect


class RegistrationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # ---------------- NAVIGATION ----------------
        self.outpatient_menu = page.locator("#lblHMIS")
        self.appointment_menu = page.get_by_text("Appointment/Consultation/Bill Management")
        self.common_counter = page.locator("#cmbCounter")
        self.counter_button = page.locator("#cntrbtnOK")
        self.registration_text = page.locator("//span[normalize-space()='Registration']")
        self.registration_link = page.locator("//a[@href='/webhmis/OPTransaction/Registration']")

        # ---------------- PATIENT INFO ----------------
        self.salutation = page.locator("select[name='Salutation']")
        self.first_name = page.locator("input[name='Patfname']")
        self.last_name = page.locator("input[name='Patlname']")
        self.gender = page.locator("select[name='Patsex']")

        # Datepicker
        self.dob_input = page.locator("#txtDOB")
        self.year_dropdown = page.locator(".ui-datepicker-year")
        self.month_dropdown = page.locator(".ui-datepicker-month")

        self.category = page.locator("select[name='Patcatgcd']")
        self.nationality = page.locator("select[name='Nationlity']")
        self.tariff = page.locator("select[name='Tariffid']")
        self.pat_type = page.locator("#cmbPatType")
        self.religion = page.locator("#cmbReligion")
        

        self.aadhaar_name = page.get_by_role("textbox", name="Adhar No. Holder Name on card")
        self.aadhaar_no = page.get_by_role("textbox", name="Adhar No.", exact=True)

        self.passport_no = page.get_by_role("textbox", name="Passport No", exact=True)

        self.event_type = page.locator("#s2id_SpecialEvnt")
        self.marital =  page.locator("#cmbMariStatus")
        
        self.blood_group = page.locator("#cmbBloodgrp")
        self.occupation = page.locator("#s2id_cmbOccupation")
        self.income = page.locator("#s2id_cmbIncomegrp")
        self.case_type = page.locator("#s2id_cmbPatCaseType")

        # ---------------- CONTACT ----------------
        self.address = page.locator("input[name='Pataddr1']")
        self.landmark = page.locator("#txtAdd2")
        self.street = page.locator("#txtAdd3")
        self.area = page.locator("#s2id_cmbArea")
        self.mobile = page.locator("#txtMobileNo")

        # ---------------- DOCTOR ----------------
        self.clinic = page.locator("select[name='Clinic']")
        self.doctor = page.locator("select[name='Doctor']")

        # ---------------- SAVE ----------------
        self.save_btn = page.locator("input[name='btnSave']")
        self.success_message = page.locator("text=Successfully")

    # ------------------------------------------------
    # NAVIGATION
    # ------------------------------------------------

    def navigate_to_registration(self):

        self.safe_click(self.outpatient_menu)
        self.wait_for_postback()

        self.safe_click(self.appointment_menu)
        self.wait_for_postback()

        self.common_counter.select_option(index=1)

        self.safe_click(self.counter_button)
        self.wait_for_postback()

        self.safe_click(self.registration_text)
        self.wait_for_postback()

        self.safe_click(self.registration_link)
        self.wait_for_postback()

    # ------------------------------------------------
    # DATE PICKER
    # ------------------------------------------------

    def select_dob(self, year, month, day):

        self.dob_input.click()

        self.year_dropdown.select_option(str(year))
        self.month_dropdown.select_option(str(month))

        self.page.locator(f"//a[text()='{day}']").click()

    # ------------------------------------------------
    # RANDOM MOBILE
    # ------------------------------------------------

    def generate_mobile(self):
        return "9" + str(random.randint(100000000, 999999999))

    # ------------------------------------------------
    # REGISTRATION FLOW
    # ------------------------------------------------

    def register_minimal(self):

        self.salutation.select_option(label="Mr.")
        self.safe_fill(self.first_name, "Suresh")
        self.safe_fill(self.last_name, "Das")

        self.gender.select_option(label="FEMALE")

        # DOB
        self.select_dob("2008", "3", "11")

        self.category.select_option(index=1)
        self.nationality.select_option(label="Indian")
        self.tariff.select_option(index=2)
        self.pat_type.select_option(index=1)
        self.religion.select_option(index=3)

        
        self.safe_fill(self.aadhaar_name, "Suresh Das")
        self.page.keyboard.press("Tab")

        self.safe_fill(self.aadhaar_no, "212334344544")
        self.page.keyboard.press("Tab")
        

        self.page.evaluate("""
        let el = document.getElementById('txtPanPasport');
        el.value = 'IND234567';
        el.dispatchEvent(new Event('keyup'));
        """)

        self.event_type.wait_for(state="visible")
        self.event_type.click()

        # WAIT for results to load
        option = self.page.locator(".select2-results li", has_text="Special Event")
        option.wait_for(state="visible")
        option.click()

        #Maritial
        self.page.locator("#cmbMariStatus").wait_for(state="visible")
        self.page.locator("#cmbMariStatus").select_option("M")  # Married


        self.blood_group.wait_for(state="visible")
        self.page.wait_for_function(
            "document.getElementById('cmbBloodgrp').disabled === false"

        )
        self.blood_group.select_option("01") #A positive


        # self.occupation.select_option(index=1)
        self.occupation.wait_for(state="visible")
        self.occupation.click()

        self.page.wait_for_selector("li.select2-result-selectable")
        self.page.locator("li.select2-result-selectable", has_text="Business").click()

        #lower_income
        
       
        #case_type


        self.safe_fill(self.address, "102, Flat No-2")
        self.safe_fill(self.landmark, "Near Metro Station")
        self.safe_fill(self.street, "LBS Road")

        #area
        self.area.wait_for(state="visible")
        self.area.click()

        # 2) Make sure the widget has focus
        self.area.focus()

        # 3) Type directly via keyboard (goes to the Select2 control)
        self.page.keyboard.type("mum", delay=80)

        # 4) Wait for AJAX results to load
        self.page.wait_for_selector(".select2-drop-active li.select2-result-selectable")

        # 5) Select first/desired option
        # (use exact text if you prefer)
        self.page.locator(
            ".select2-drop-active li.select2-result-selectable",
            has_text="Mumbai"
        ).first.click()

        # self.safe_fill(self.mobile, self.generate_mobile())

        self.mobile.wait_for(state="visible")

        # This is the cleaner way to check if it's ready for input
        expect(self.mobile).to_be_editable() 

        self.mobile.fill("") # Clear if necessary
        self.mobile.type(self.generate_mobile(), delay=80)
                

        self.clinic.select_option(index=1)
        self.doctor.select_option(index=1)

        with self.page.expect_navigation():
            self.safe_click(self.save_btn)

        self.wait_for_postback()

    # ------------------------------------------------
    # VALIDATION
    # ------------------------------------------------

    def verify_registration_success(self):
        self.verify_element_visible(self.success_message)
        