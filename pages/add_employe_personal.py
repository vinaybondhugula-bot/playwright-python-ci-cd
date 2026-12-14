from playwright.sync_api import Page,expect

class PersonalDetailsPage:

    def __init__(self,page:Page):
        self.page = page

        # locators
        #self.nationality = page.locator(".oxd-input-group").filter(
        #    has=page.get_by_text("Nationality",exact=True)).locator(".oxd-select-text")
        self.nationality = page.get_by_text(
            "Nationality", exact=True
            ).locator("xpath=../../..").locator(".oxd-select-text")
        self.marital_status = page.locator(".oxd-input-group").filter(
            has=page.get_by_text("Marital Status",exact=True)).locator(".oxd-select-text")
        self.gender_group = page.locator(".oxd-input-group").filter(
        	has=page.get_by_text("Gender", exact=True)
        	)
        self.female = page.get_by_text("Female",exact=True)
        self.male = page.get_by_text("Male",exact=True)
        self.Expiry_date = page.locator(".oxd-input-group").filter(
            has=page.get_by_text("License Expiry Date",exact=True)
            ).locator("input")
        
        self.attachment_add_button = page.get_by_role("button",name="Add")
        self.file_input = page.locator("input[type='file']")
        self.browse_button = page.locator(".oxd-file-button")
        
    #def select_nationality(self,country):
    #    self.nationality.click()
    #    self.page.get_by_text(country,exact=True).click()
    def select_nationality(self, country):
        expect(self.nationality).to_be_visible(timeout=15000)
        self.nationality.click()

        country_option = self.page.get_by_text(country, exact=True)
        expect(country_option).to_be_visible(timeout=15000)
        country_option.click()

    def verify_nationality(self,country):
        expect(self.nationality).to_contain_text(country)
    
    def select_marital_status(self,status):
        self.marital_status.click()
        self.page.get_by_text(status,exact=True).click()

    def verify_marital_status(self,status):
        expect(self.marital_status).to_contain_text(status)

    def select_gender(self,gender):
        self.page.get_by_label(gender).check()

    def verify_gender(self,gender):
        expect(self.page.get_by_role("radio",name=gender)).to_be_checked()

    def enter_expiry_date(self,date):
    	self.Expiry_date.fill(date)
    #    self.Expiry_date.scroll_into_view_if_needed()

    def verify_expiry_date(self,date):
        expect(self.Expiry_date).to_have_value(date)

    def upload_attachment(self,file_path):
        expect(self.attachment_add_button).to_be_visible()
        self.attachment_add_button.click()

        expect(self.browse_button).to_be_visible()
        self.file_input.set_input_files(file_path)

        #expect(self.file_input).to_be_attached(timeout=10000)
        #self.file_input.set_input_files(file_path)
        print("Attachment uploaded successfully")

    def verify_attachment_upload(self,filename):
        expect(self.page.locator(".oxd-file-input-div")).to_be_visible()
        expect(self.page.get_by_text(filename,exact=True)).to_be_visible()

    def select_gender(self, gender):
    	gender_option = self.gender_group.locator(
    		".oxd-radio-wrapper"
    		).filter(has_text=gender).locator("label")
    	gender_option.click()

    def verify_gender(self, gender):
        gender_radio = self.gender_group.locator(
            ".oxd-radio-wrapper"
        ).filter(has_text=gender).locator("input[type='radio']")

        expect(gender_radio).to_be_checked()





