from time import sleep
import os

from Utils.readlocators import read_locators

# Get the current directory and construct relative path to excel file
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(current_dir, "excel_files", "projectly_locators (5).xlsx")

loc = read_locators(path,"datas")

class LoginPage:
    def __init__(self,driver):
        self.driver = driver

    def login_account(self):
        self.driver.find_element(*loc['Login_account']).click()


    def choose_account(self):
        self.driver.find_element(*loc['choose_account']).click()
#common methods
    def settings(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)  # Wait for page to load
        wait = WebDriverWait(self.driver, 20)
        try:
            settings_btn = wait.until(EC.element_to_be_clickable(loc['settings']))
            settings_btn.click()
        except:
            try:
                # Fallback: find settings icon by class
                settings_btn = self.driver.find_element("xpath", "//i[@class='fa-gear fa-regular icon nav-icon']")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", settings_btn)
                sleep(1)
                self.driver.execute_script("arguments[0].click();", settings_btn)
            except:
                # Alternative: find any settings element
                settings_btn = self.driver.find_element("xpath", "//*[contains(@class, 'fa-gear')]")
                self.driver.execute_script("arguments[0].click();", settings_btn)

    def project_templates(self):
        self.driver.find_element(*loc['project_templates']).click()

    def add_custom_template(self):
        self.driver.find_element(*loc['Add_custom_template']).click()


    def select_type(self):
        self.driver.find_element(*loc['select_type']).click()

    def add_template_name(self,data):
        self.driver.find_element("xpath","//span[@placeholder='Add Template Name']").send_keys(data)
    
    def edit_template_name(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.keys import Keys
        
        sleep(2)
        try:
            # Try the existed template name locator
            wait = WebDriverWait(self.driver, 10)
            template_name = wait.until(EC.presence_of_element_located(loc['Add_template_name(existed)']))
            
            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", template_name)
            sleep(1)
            
            # Click to focus
            template_name.click()
            sleep(1)
            
            # Select all and delete
            template_name.send_keys(Keys.CONTROL + "a")
            sleep(0.5)
            template_name.send_keys(Keys.DELETE)
            sleep(0.5)
            
            # Send new data
            template_name.send_keys(data)
            sleep(1)
        except:
            # Try alternative approach - find by class
            try:
                template_name = self.driver.find_element("xpath", "//span[contains(@class, 'template-name')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", template_name)
                sleep(1)
                template_name.click()
                sleep(1)
                template_name.send_keys(Keys.CONTROL + "a")
                sleep(0.5)
                template_name.send_keys(data)
            except:
                # Last resort - use JavaScript
                template_name = self.driver.find_element(*loc['Add_template_name(existed)'])
                self.driver.execute_script("arguments[0].textContent = arguments[1];", template_name, data)

    def add_template_description(self,data):
        self.driver.find_element(*loc['Add_template_description']).send_keys(data)



    def add_milestone(self):
        """Click Add Milestone button to open form"""
        try:
            # Try Excel locator first
            add_btn = self.driver.find_element(*loc['Add_milestone'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", add_btn)
            sleep(1)
            add_btn.click()
            print("✓ Add Milestone button clicked using Excel locator")
        except:
            # Fallback xpaths
            fallback_xpaths = [
                "//button[contains(text(), 'Add Milestone')]",
                "//button[text()='Add Milestone']",
                "//button[@id='add-milestone']",
                "//button[contains(@class, 'add-milestone')]",
                "//a[contains(text(), 'Add Milestone')]",
                "//span[contains(text(), 'Add Milestone')]"
            ]
            
            for xpath in fallback_xpaths:
                try:
                    add_btn = self.driver.find_element("xpath", xpath)
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", add_btn)
                    sleep(1)
                    add_btn.click()
                    print(f"✓ Add Milestone button clicked using fallback: {xpath}")
                    break
                except:
                    continue

    def milestone_textfield(self,data):
        self.driver.find_element(*loc['enter_milestone_name_tf']).send_keys(data)

    def Add_milestone_button(self):
        """Click Add Milestone button to save milestone"""
        try:
            # Try Excel locator first
            add_btn = self.driver.find_element(*loc['Add_milestone_button'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", add_btn)
            sleep(1)
            add_btn.click()
            print("✓ Add Milestone button (save) clicked using Excel locator")
        except:
            # Fallback xpaths
            fallback_xpaths = [
                "//button[contains(text(), 'Add Milestone')]",
                "//button[text()='Add Milestone']",
                "//button[@type='submit']",
                "//button[contains(@class, 'submit')]",
                "//button[contains(@class, 'add')]"
            ]
            
            for xpath in fallback_xpaths:
                try:
                    add_btn = self.driver.find_element("xpath", xpath)
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", add_btn)
                    sleep(1)
                    add_btn.click()
                    print(f"✓ Add Milestone button (save) clicked using fallback: {xpath}")
                    break
                except:
                    continue


    def close_button(self):
        self.driver.find_element(*loc['close_button']).click()

    def add_new(self):
        self.driver.find_element(*loc['Add_new']).click()

    def add_task_title(self,data):
        self.driver.find_element(*loc['Add_task_title']).send_keys(data)

    def day_textfield(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)
        try:
            # Try normal approach first
            day = self.driver.find_element(*loc['day_textfield'])
            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", day)
            sleep(1)
            day.click()
            sleep(1)
            day.clear()
            sleep(1)
            day.send_keys(data)
        except:
            # If normal approach fails, use JavaScript
            day = self.driver.find_element(*loc['day_textfield'])
            self.driver.execute_script("arguments[0].value = '';", day)
            self.driver.execute_script("arguments[0].value = arguments[1];", day, data)

    def hour_textfield(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)
        try:
            # Try normal approach first
            hour = self.driver.find_element(*loc['hour_textfield'])
            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", hour)
            sleep(1)
            hour.click()
            sleep(1)
            hour.clear()
            sleep(1)
            hour.send_keys(data)
        except:
            # If normal approach fails, use JavaScript
            hour = self.driver.find_element(*loc['hour_textfield'])
            self.driver.execute_script("arguments[0].value = '';", hour)
            self.driver.execute_script("arguments[0].value = arguments[1];", hour, data)
    def save_button(self):
        self.driver.find_element(*loc['save_button']).click()
#end
# class ProjectTemplate:
#     def __init__(self, driver):
#         self.driver = driver

    def select_existing_temp(self, template_name=None):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        if template_name:
            # If template name is provided, find it dynamically
            try:
                wait = WebDriverWait(self.driver, 10)
                template = wait.until(EC.element_to_be_clickable(("xpath", f"//span[contains(text(), '{template_name}')]")))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", template)
                sleep(1)
                template.click()
            except:
                # Fallback to JavaScript click
                template = self.driver.find_element("xpath", f"//span[contains(text(), '{template_name}')]")
                self.driver.execute_script("arguments[0].click();", template)
        else:
            # Use the locator from Excel (original behavior)
            try:
                self.driver.find_element(*loc['select_existing_temp']).click()
            except:
                # If locator fails, try to click the first visible template
                templates = self.driver.find_elements("xpath", "//div[contains(@class, 'template')]//span")
                if templates:
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", templates[0])
                    sleep(1)
                    templates[0].click()

    def plus_add_milestone(self):
        self.driver.find_element(*loc['plus_add_milestone']).click()

    def existing_temp_mil_tf(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            field = wait.until(EC.presence_of_element_located(loc['existing_temp_mil_tf']))
            field.send_keys(data)
        except:
            try:
                # Fallback: find milestone input field
                field = self.driver.find_element("xpath", "//input[@placeholder='Enter Milestone name']")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
                sleep(1)
                field.send_keys(data)
            except:
                # Alternative: find any visible input with form-control class
                field = self.driver.find_element("xpath", "//input[@class='form-control inline-input']")
                field.send_keys(data)

    def Add_new(self):
        self.driver.find_element(*loc['Add_new']).click()

    def tag(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Find all tag icons and click the last one (for newly added task)
        tag_icons = self.driver.find_elements("xpath", "//i[@class='fa-regular fa-tag']")
        if tag_icons:
            last_tag = tag_icons[-1]
            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", last_tag)
            sleep(1)
            # Click using JavaScript if normal click fails
            try:
                last_tag.click()
            except:
                self.driver.execute_script("arguments[0].click();", last_tag)
        else:
            # Fallback to original locator
            wait = WebDriverWait(self.driver, 10)
            tag_icon = wait.until(EC.element_to_be_clickable(loc['tag']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", tag_icon)
            sleep(1)
            try:
                tag_icon.click()
            except:
                self.driver.execute_script("arguments[0].click();", tag_icon)

    def search_box_in_tag(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(3)
        wait = WebDriverWait(self.driver, 10)
        try:
            # Wait for search box to be present
            search_box = wait.until(EC.presence_of_element_located(loc['search box inside tag']))
            # Try to make it visible and clickable
            self.driver.execute_script("arguments[0].scrollIntoView(true);", search_box)
            sleep(1)
            # Click first
            try:
                search_box.click()
            except:
                self.driver.execute_script("arguments[0].click();", search_box)
            sleep(1)
            # Clear and send keys
            search_box.clear()
            search_box.send_keys(data)
        except:
            # Fallback: use JavaScript to set value
            search_box = self.driver.find_element(*loc['search box inside tag'])
            self.driver.execute_script("arguments[0].value = arguments[1];", search_box, data)
            # Trigger input event
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", search_box)
    
    def search_box_in_usericon(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(3)
        wait = WebDriverWait(self.driver, 10)
        try:
            # Wait for search box to be present
            search_box = wait.until(EC.presence_of_element_located(loc['search_box inside usericon']))
            # Try to make it visible and clickable
            self.driver.execute_script("arguments[0].scrollIntoView(true);", search_box)
            sleep(1)
            # Click first
            try:
                search_box.click()
            except:
                self.driver.execute_script("arguments[0].click();", search_box)
            sleep(1)
            # Clear and send keys
            search_box.clear()
            search_box.send_keys(data)
        except:
            # Fallback: use JavaScript to set value
            search_box = self.driver.find_element(*loc['search_box inside usericon'])
            self.driver.execute_script("arguments[0].value = arguments[1];", search_box, data)
            # Trigger input event
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", search_box)

    def username(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            username_icon = wait.until(EC.element_to_be_clickable(loc['username']))
            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", username_icon)
            sleep(1)
            username_icon.click()
        except:
            # Try JavaScript click
            username_icon = self.driver.find_element(*loc['username'])
            self.driver.execute_script("arguments[0].click();", username_icon)
    
    def user_icon(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Find all user icons and click the last one (for newly added task)
        user_icons = self.driver.find_elements("xpath", "//i[@class='fa-solid fa-user-plus pj-fs-10']")
        if user_icons:
            last_user_icon = user_icons[-1]
            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", last_user_icon)
            sleep(1)
            try:
                last_user_icon.click()
            except:
                # Try JavaScript click
                self.driver.execute_script("arguments[0].click();", last_user_icon)
        else:
            # Fallback to original locator
            wait = WebDriverWait(self.driver, 10)
            try:
                user_icon = wait.until(EC.element_to_be_clickable(loc['user_icon']))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", user_icon)
                sleep(1)
                user_icon.click()
            except:
                user_icon = self.driver.find_element(*loc['user_icon'])
                self.driver.execute_script("arguments[0].click();", user_icon)

    def dropdown(self):
        self.driver.find_element(*loc['Dropdown']).click()
    
    def add_btn(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            add_button = wait.until(EC.element_to_be_clickable(loc['Add_btn']))
            add_button.click()
        except:
            # Try JavaScript click
            add_button = self.driver.find_element(*loc['Add_btn'])
            self.driver.execute_script("arguments[0].click();", add_button)

    def forms(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try to find Forms option by text
            forms_option = wait.until(EC.element_to_be_clickable(("xpath", "//span[text()='Forms']")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", forms_option)
            sleep(1)
            forms_option.click()
        except:
            try:
                # Alternative: Find by containing text
                forms_option = self.driver.find_element("xpath", "//span[contains(text(), 'Forms')]")
                self.driver.execute_script("arguments[0].click();", forms_option)
            except:
                # Last resort: Use the locator if it exists
                try:
                    forms_option = self.driver.find_element(*loc['Forms'])
                    self.driver.execute_script("arguments[0].click();", forms_option)
                except:
                    print("Forms option not found - please select manually")
                    raise

    def search_textfield(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(3)  # Wait for search box to appear after clicking Forms
        wait = WebDriverWait(self.driver, 15)
        try:
            # Wait for the search field to be present and visible
            search_field = wait.until(EC.visibility_of_element_located(loc['Search_textfield']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", search_field)
            sleep(1)
            search_field.click()
            sleep(1)
            search_field.clear()
            search_field.send_keys(data)
            sleep(2)
        except:
            try:
                # Fallback: try to find any visible input with form-control class
                search_field = self.driver.find_element("xpath", "//input[@class='form-control' and not(@type='hidden')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", search_field)
                sleep(1)
                search_field.click()
                sleep(1)
                search_field.send_keys(data)
                sleep(2)
            except:
                # Last resort: find the most recent input field
                inputs = self.driver.find_elements("xpath", "//input[@type='text']")
                if inputs:
                    last_input = inputs[-1]
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", last_input)
                    sleep(1)
                    last_input.click()
                    sleep(1)
                    last_input.send_keys(data)

    def form_option(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        sleep(3)  # Wait for search results to appear
        wait = WebDriverWait(self.driver, 15)
        try:
            form_opt = wait.until(EC.element_to_be_clickable(loc['Form_option']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", form_opt)
            sleep(1)
            form_opt.click()
        except:
            try:
                # Fallback: find first item-name div
                form_opt = self.driver.find_element("xpath", "//div[@class='item-name']")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", form_opt)
                sleep(1)
                self.driver.execute_script("arguments[0].click();", form_opt)
            except:
                # Last resort: find any clickable search result
                form_opt = self.driver.find_element(*loc['Form_option'])
                self.driver.execute_script("arguments[0].click();", form_opt)


    def form_link(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)  # Wait for form link to appear
        wait = WebDriverWait(self.driver, 15)
        try:
            link = wait.until(EC.element_to_be_clickable(loc['Form_link']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", link)
            sleep(1)
            link.click()
        except:
            try:
                # Fallback: find by class text-primary
                link = self.driver.find_element("xpath", "//span[@class='text-primary']")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", link)
                sleep(1)
                self.driver.execute_script("arguments[0].click();", link)
            except:
                # Last resort: use locator
                link = self.driver.find_element(*loc['Form_link'])
                self.driver.execute_script("arguments[0].click();", link)
            self.driver.execute_script("arguments[0].click();", link)

    def form_checkbox(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # For checkbox - click the label or input
            checkbox = wait.until(EC.element_to_be_clickable(loc['Form_checkbox']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)
            sleep(1)
            checkbox.click()
        except:
            try:
                # Try finding checkbox input directly
                checkbox = self.driver.find_element("xpath", "(//input[@type='checkbox'])[1]")
                self.driver.execute_script("arguments[0].click();", checkbox)
            except:
                checkbox = self.driver.find_element(*loc['Form_checkbox'])
                self.driver.execute_script("arguments[0].click();", checkbox)

    def upload_file(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            upload = wait.until(EC.element_to_be_clickable(loc['Upload_file']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", upload)
            sleep(1)
            upload.click()
        except:
            upload = self.driver.find_element(*loc['Upload_file'])
            self.driver.execute_script("arguments[0].click();", upload)

    def document_status(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # For radio button - click the label
            status = wait.until(EC.element_to_be_clickable(loc['Document_status']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", status)
            sleep(1)
            status.click()
        except:
            try:
                # Try finding radio button input directly
                status = self.driver.find_element("xpath", "(//input[@type='radio'])[1]")
                self.driver.execute_script("arguments[0].click();", status)
            except:
                status = self.driver.find_element(*loc['Document_status'])
                self.driver.execute_script("arguments[0].click();", status)

    def document_description(self,desc):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            desc_field = wait.until(EC.presence_of_element_located(loc['Document_description']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", desc_field)
            sleep(1)
            desc_field.click()
            sleep(1)
            desc_field.clear()
            desc_field.send_keys(desc)
        except:
            desc_field = self.driver.find_element(*loc['Document_description'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", desc_field)
            sleep(1)
            desc_field.send_keys(desc)

    def requires_review(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # For radio button - click the label
            review = wait.until(EC.element_to_be_clickable(loc['Requires_review']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", review)
            sleep(1)
            review.click()
        except:
            try:
                # Try finding radio button for "Yes" option
                review = self.driver.find_element("xpath", "(//input[@type='radio'])[3]")
                self.driver.execute_script("arguments[0].click();", review)
            except:
                review = self.driver.find_element(*loc['Requires_review'])
                self.driver.execute_script("arguments[0].click();", review)

    def approval_date(self,date):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            date_field = wait.until(EC.presence_of_element_located(loc['Approval_date']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", date_field)
            sleep(1)
            date_field.click()
            sleep(2)  # Wait for calendar to appear
            # Clear and send keys
            date_field.clear()
            sleep(1)
            date_field.send_keys(date)
            sleep(1)
            # Press Enter to close calendar
            from selenium.webdriver.common.keys import Keys
            date_field.send_keys(Keys.ENTER)
        except:
            try:
                date_field = self.driver.find_element(*loc['Approval_date'])
                self.driver.execute_script("arguments[0].scrollIntoView(true);", date_field)
                sleep(1)
                # Use JavaScript to set value
                self.driver.execute_script("arguments[0].value = arguments[1];", date_field, date)
                # Trigger change event
                self.driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", date_field)
            except:
                date_field = self.driver.find_element("xpath", "//input[contains(@class, 'flatpickr')]")
                date_field.send_keys(date)

    # Form dialog box fields for TC005
    def company_name(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try to find input field by index (first input in form)
            field = wait.until(EC.presence_of_element_located(("xpath", "(//input[@type='text'])[1]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(data)
        except:
            # Alternative: find by class
            field = self.driver.find_element("xpath", "(//input[@class='form-control ng-untouched ng-pristine ng-valid'])[1]")
            field.send_keys(data)
    
    def primary_business_objective(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Second input field
            field = wait.until(EC.presence_of_element_located(("xpath", "(//input[@type='text'])[2]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(data)
        except:
            field = self.driver.find_element("xpath", "(//input[@class='form-control ng-untouched ng-pristine ng-valid'])[2]")
            field.send_keys(data)
    
    def project_scope_description(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # First textarea
            field = wait.until(EC.presence_of_element_located(("xpath", "(//textarea[@class='form-control ng-untouched ng-pristine ng-valid'])[1]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(data)
        except:
            field = self.driver.find_element("xpath", "//textarea")
            field.send_keys(data)
    
    def project_priority(self, priority="High"):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Click on the priority radio button by label text
            priority_option = wait.until(EC.element_to_be_clickable(("xpath", f"//label[contains(text(), '{priority}')]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", priority_option)
            sleep(1)
            priority_option.click()
        except:
            # Try clicking the input directly
            priority_option = self.driver.find_element("xpath", f"(//label[@class='form-check-label'])[1]")
            self.driver.execute_script("arguments[0].click();", priority_option)
    
    def desired_start_date(self, date):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Third input field (after company name and objective)
            field = wait.until(EC.presence_of_element_located(("xpath", "(//input[@type='text'])[3]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(date)
        except:
            field = self.driver.find_element("xpath", "(//input[@class='form-control ng-untouched ng-pristine ng-valid'])[3]")
            field.send_keys(date)
    
    def desired_completion_date(self, date):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Fourth input field
            field = wait.until(EC.presence_of_element_located(("xpath", "(//input[@type='text'])[4]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(date)
        except:
            field = self.driver.find_element("xpath", "(//input[@class='form-control ng-untouched ng-pristine ng-valid'])[4]")
            field.send_keys(date)
    
    def contact_name(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Fifth input field
            field = wait.until(EC.presence_of_element_located(("xpath", "(//input[@type='text'])[5]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(data)
        except:
            field = self.driver.find_element("xpath", "(//input[@class='form-control ng-untouched ng-pristine ng-valid'])[5]")
            field.send_keys(data)
    
    def contact_email(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Email input field
            field = wait.until(EC.presence_of_element_located(("xpath", "//input[@type='email']")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(data)
        except:
            # Sixth input field
            field = self.driver.find_element("xpath", "(//input[@type='text'])[6]")
            field.send_keys(data)
    
    def communication_channel(self, channel="Email"):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Click on the channel radio button by label text
            channel_option = wait.until(EC.element_to_be_clickable(("xpath", f"//label[contains(text(), '{channel}')]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", channel_option)
            sleep(1)
            channel_option.click()
        except:
            # Try second radio button group
            channel_option = self.driver.find_element("xpath", f"(//label[@class='form-check-label'])[2]")
            self.driver.execute_script("arguments[0].click();", channel_option)
    
    def additional_notes(self, data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Second textarea (first is project scope)
            field = wait.until(EC.presence_of_element_located(("xpath", "(//textarea[@class='form-control ng-untouched ng-pristine ng-valid'])[2]")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
            sleep(1)
            field.clear()
            field.send_keys(data)
        except:
            # Try last textarea
            textareas = self.driver.find_elements("xpath", "//textarea")
            if len(textareas) > 1:
                textareas[-1].send_keys(data)
            else:
                textareas[0].send_keys(data)

    def cancel_button(self):
        self.driver.find_element(*loc['cancel_button']).click()

    def select_template(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            btn = wait.until(EC.element_to_be_clickable(loc['Select_template']))
            btn.click()
        except:
            # Fallback: find by text or class
            btn = self.driver.find_element("xpath", "//span[contains(text(), 'Select')]")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
            sleep(1)
            self.driver.execute_script("arguments[0].click();", btn)

    def use_template_button(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            btn = wait.until(EC.element_to_be_clickable(loc['Use_template_button']))
            btn.click()
        except:
            # Fallback: find by text
            btn = self.driver.find_element("xpath", "//button[contains(text(), 'Use template')]")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
            sleep(1)
            self.driver.execute_script("arguments[0].click();", btn)

    def add_account(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            add_acc = wait.until(EC.element_to_be_clickable(loc['Add_account']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", add_acc)
            sleep(1)
            add_acc.click()
        except:
            try:
                # Fallback: find input field "Add or choose existing account"
                add_acc = wait.until(EC.element_to_be_clickable(("xpath", "//input[@placeholder='Add or choose existing account']")))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", add_acc)
                sleep(1)
                add_acc.click()
            except:
                try:
                    # Alternative: find by partial placeholder
                    add_acc = self.driver.find_element("xpath", "//input[contains(@placeholder, 'choose existing')]")
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", add_acc)
                    sleep(1)
                    self.driver.execute_script("arguments[0].click();", add_acc)
                except:
                    # Last resort: find first input in account section
                    add_acc = self.driver.find_element("xpath", "(//input[@type='text'])[1]")
                    self.driver.execute_script("arguments[0].click();", add_acc)

    def account_name(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)  # Wait for dropdown to appear
        wait = WebDriverWait(self.driver, 15)
        try:
            # Try Excel locator first
            account = wait.until(EC.element_to_be_clickable(loc['Account name from dropdown']))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", account)
            sleep(1)
            self.driver.execute_script("arguments[0].click();", account)
        except:
            try:
                # Fallback: Click on "(Demo) NextGen Retail Ltd." from dropdown list
                account = wait.until(EC.element_to_be_clickable(("xpath", "//*[contains(text(), 'NextGen')]")))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", account)
                sleep(1)
                self.driver.execute_script("arguments[0].click();", account)
            except:
                try:
                    # Alternative: Find by exact text
                    account = self.driver.find_element("xpath", "//*[contains(text(), '(Demo) NextGen Retail Ltd.')]")
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", account)
                    sleep(1)
                    self.driver.execute_script("arguments[0].click();", account)
                except:
                    # Last resort: Click first item in dropdown list
                    accounts = self.driver.find_elements("xpath", "//div[contains(@class, 'dropdown') or contains(@class, 'list')]//div[contains(@class, 'item')]")
                    if accounts and len(accounts) > 0:
                        self.driver.execute_script("arguments[0].click();", accounts[0])

    def next_button(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            btn = wait.until(EC.element_to_be_clickable(loc['Next button']))
            btn.click()
        except:
            # Fallback: find by button text
            btn = self.driver.find_element("xpath", "//button[contains(text(), 'Next')]")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
            sleep(1)
            self.driver.execute_script("arguments[0].click();", btn)

    def project_type(self, type_name="Internal"):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            proj_type = wait.until(EC.element_to_be_clickable(loc['Project_type']))
            proj_type.click()
        except:
            try:
                # Fallback: find radio button by label text
                proj_type = self.driver.find_element("xpath", f"//label[contains(text(), '{type_name}')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", proj_type)
                sleep(1)
                self.driver.execute_script("arguments[0].click();", proj_type)
            except:
                # Alternative: find first radio button for project type
                proj_type = self.driver.find_element("xpath", "(//input[@type='radio'])[1]")
                self.driver.execute_script("arguments[0].click();", proj_type)

    def project_name(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            name_field = wait.until(EC.presence_of_element_located(loc['Project_name']))
            name_field.clear()
            name_field.send_keys(data)
        except:
            try:
                # Fallback: find input under "Project Name" label
                name_field = self.driver.find_element("xpath", "//label[contains(text(), 'Project Name')]/following-sibling::input")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", name_field)
                sleep(1)
                name_field.clear()
                name_field.send_keys(data)
            except:
                try:
                    # Alternative: find by formcontrolname
                    name_field = self.driver.find_element("xpath", "//input[@formcontrolname='name' or @formcontrolname='projectName']")
                    name_field.clear()
                    name_field.send_keys(data)
                except:
                    # Last resort: find first visible text input in the form
                    name_field = self.driver.find_element("xpath", "//input[@type='text' and not(@disabled)]")
                    name_field.send_keys(data)

    def project_template(self):
        self.driver.find_element(*loc['project_templates']).click()

    def milestones(self):
        self.driver.find_element(*loc['Milestones']).click()

    def startdate(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(1)
        try:
            # Find by label
            date_field = self.driver.find_element("xpath", "//label[text()='Start Date']/following-sibling::input")
            date_field.clear()
            date_field.send_keys(data)
        except:
            try:
                # Find second date input
                date_field = self.driver.find_element("xpath", "(//input[@type='date'])[1]")
                date_field.send_keys(data)
            except:
                # Excel locator
                date_field = self.driver.find_element(*loc['StartDate'])
                date_field.send_keys(data)

    def expected_closure_date(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            date_field = wait.until(EC.presence_of_element_located(loc['Expected Closure Date']))
            date_field.clear()
            date_field.send_keys(data)
        except:
            try:
                # Fallback: find input under "Expected Closure Date" label
                date_field = self.driver.find_element("xpath", "//label[contains(text(), 'Expected Closure Date')]/following-sibling::input")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", date_field)
                sleep(1)
                date_field.clear()
                date_field.send_keys(data)
            except:
                try:
                    # Alternative: find second date input
                    date_field = self.driver.find_element("xpath", "(//input[@type='date'])[2]")
                    date_field.clear()
                    date_field.send_keys(data)
                except:
                    # Last resort: find any date input after start date
                    date_fields = self.driver.find_elements("xpath", "//input[contains(@class, 'date') or @type='date']")
                    if len(date_fields) > 1:
                        date_fields[1].send_keys(data)

    def billing_model(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            billing = wait.until(EC.element_to_be_clickable(loc['Billing Model']))
            billing.click()
        except:
            try:
                # Fallback: find dropdown showing "Fixed Cost Project"
                billing = self.driver.find_element("xpath", "//label[contains(text(), 'Billing Model')]/following-sibling::select")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", billing)
                sleep(1)
                billing.click()
            except:
                try:
                    # Alternative: find by formcontrolname
                    billing = self.driver.find_element("xpath", "//select[@formcontrolname='billingModel']")
                    self.driver.execute_script("arguments[0].click();", billing)
                except:
                    # Last resort: find select element containing "Fixed Cost"
                    billing = self.driver.find_element("xpath", "//select[contains(., 'Fixed Cost')]")
                    self.driver.execute_script("arguments[0].click();", billing)


    def annual_recurring(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            field = wait.until(EC.presence_of_element_located(loc['Annual_Recurring']))
            field.clear()
            field.send_keys(data)
        except:
            try:
                # Fallback: find by formcontrolname or placeholder
                field = self.driver.find_element("xpath", "//input[@formcontrolname='billingType' or contains(@placeholder, 'Billing')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", field)
                sleep(1)
                field.clear()
                field.send_keys(data)
            except:
                # Alternative: find input after billing model
                field = self.driver.find_element("xpath", "(//input[@type='text'])[last()]")
                field.send_keys(data)

    def annual_recurring_revenue(self,data):
        self.driver.find_element(*loc['Annuak_Recurring_Revenue']).send_keys(data)

    def project_duration(self):
        self.driver.find_element(*loc['Project_Duration']).click()

    def expected_deal_value(self,data):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            value_field = wait.until(EC.presence_of_element_located(loc['Expected Deal Value']))
            value_field.clear()
            value_field.send_keys(data)
        except:
            try:
                # Fallback: find input with placeholder "Enter expected Deal Value"
                value_field = self.driver.find_element("xpath", "//input[@placeholder='Enter expected Deal Value']")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", value_field)
                sleep(1)
                value_field.clear()
                value_field.send_keys(data)
            except:
                try:
                    # Alternative: find by label
                    value_field = self.driver.find_element("xpath", "//label[contains(text(), 'Expected Deal Value')]/following-sibling::div//input")
                    value_field.clear()
                    value_field.send_keys(data)
                except:
                    # Last resort: find input with $ prefix
                    value_field = self.driver.find_element("xpath", "//div[contains(text(), '$')]/following-sibling::input")
                    value_field.send_keys(data)


    def project_owner(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            owner = wait.until(EC.element_to_be_clickable(loc['Project Owner']))
            owner.click()
        except:
            try:
                # Fallback: find any select element (first one after scrolling)
                selects = self.driver.find_elements("xpath", "//select")
                if selects:
                    for select in selects:
                        if select.is_displayed():
                            self.driver.execute_script("arguments[0].scrollIntoView(true);", select)
                            sleep(1)
                            select.click()
                            break
            except:
                try:
                    # Alternative: find by any select with options
                    owner = self.driver.find_element("xpath", "(//select)[1]")
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", owner)
                    sleep(1)
                    self.driver.execute_script("arguments[0].click();", owner)
                except:
                    pass

    def michael_brown(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import Select
        
        sleep(2)
        wait = WebDriverWait(self.driver, 15)
        try:
            # Try Excel locator first
            michael = wait.until(EC.element_to_be_clickable(loc['Michael Brown']))
            michael.click()
            print("✓ Michael Brown selected using Excel locator")
        except:
            try:
                # Fallback: find first visible select, click it, then select Michael Brown
                selects = self.driver.find_elements("xpath", "//select")
                print(f"Found {len(selects)} select elements")
                for i, select_elem in enumerate(selects):
                    if select_elem.is_displayed():
                        print(f"Trying select element {i+1}")
                        # Scroll to element
                        self.driver.execute_script("arguments[0].scrollIntoView(true);", select_elem)
                        sleep(1)
                        # Use Select class to select by visible text (no need to click for select)
                        select = Select(select_elem)
                        options = [opt.text for opt in select.options]
                        print(f"Available options: {options}")
                        try:
                            select.select_by_visible_text("Michael Brown")
                            print("✓ Michael Brown selected from dropdown")
                            break
                        except Exception as e:
                            print(f"Failed to select from dropdown {i+1}: {e}")
                            continue
            except Exception as e:
                print(f"✗ All methods failed: {e}")
                # Alternative: find option by text and select it
                try:
                    michael = self.driver.find_element("xpath", "//option[contains(text(), 'Michael Brown')]")
                    self.driver.execute_script("arguments[0].selected = true;", michael)
                    print("✓ Michael Brown selected using JavaScript")
                except:
                    print("✗ Could not select Michael Brown - MANUAL REQUIRED")

    def project_owner_customer(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(self.driver, 10)
        try:
            # Try Excel locator first
            owner_customer = wait.until(EC.element_to_be_clickable(loc['Project Owner Customer']))
            owner_customer.click()
        except:
            try:
                # Fallback: find second visible select element
                selects = self.driver.find_elements("xpath", "//select")
                visible_selects = [s for s in selects if s.is_displayed()]
                if len(visible_selects) > 1:
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", visible_selects[1])
                    sleep(1)
                    visible_selects[1].click()
            except:
                try:
                    # Alternative: find by index
                    owner_customer = self.driver.find_element("xpath", "(//select)[2]")
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", owner_customer)
                    sleep(1)
                    self.driver.execute_script("arguments[0].click();", owner_customer)
                except:
                    pass

    def daniel_lee(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import Select
        
        sleep(2)
        wait = WebDriverWait(self.driver, 15)
        try:
            # Try Excel locator first
            daniel = wait.until(EC.element_to_be_clickable(loc['Daniel Lee']))
            daniel.click()
            print("✓ Daniel Lee selected using Excel locator")
        except:
            try:
                # Fallback: find second visible select (skip first one which is Project Owner)
                selects = self.driver.find_elements("xpath", "//select")
                visible_selects = [s for s in selects if s.is_displayed()]
                print(f"Found {len(visible_selects)} visible select elements")
                if len(visible_selects) > 1:
                    # Scroll to second select
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", visible_selects[1])
                    sleep(1)
                    # Use Select class to select Daniel Lee
                    select = Select(visible_selects[1])
                    options = [opt.text for opt in select.options]
                    print(f"Available options in second dropdown: {options}")
                    select.select_by_visible_text("Daniel Lee")
                    print("✓ Daniel Lee selected from dropdown")
            except Exception as e:
                print(f"✗ Failed to select Daniel Lee: {e}")
                # Alternative: find option by text
                try:
                    daniel = self.driver.find_element("xpath", "//option[contains(text(), 'Daniel Lee')]")
                    self.driver.execute_script("arguments[0].selected = true;", daniel)
                    print("✓ Daniel Lee selected using JavaScript")
                except:
                    print("✗ Could not select Daniel Lee - MANUAL REQUIRED")

    def button(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        sleep(2)
        wait = WebDriverWait(self.driver, 15)
        try:
            # Try Excel locator first
            btn = wait.until(EC.element_to_be_clickable(loc['Button']))
            btn.click()
            print("✓ Submit button clicked using Excel locator")
        except:
            try:
                # Fallback: find Submit button
                btn = self.driver.find_element("xpath", "//button[contains(text(), 'Submit')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
                sleep(1)
                self.driver.execute_script("arguments[0].click();", btn)
                print("✓ Submit button clicked using text search")
            except:
                try:
                    # Alternative: find primary button
                    btn = self.driver.find_element("xpath", "//button[@type='submit' or contains(@class, 'btn-primary')]")
                    self.driver.execute_script("arguments[0].click();", btn)
                    print("✓ Submit button clicked using type/class")
                except Exception as e:
                    print(f"✗ Could not click Submit button: {e}")
                    print("✗ Submit button - MANUAL REQUIRED")

    def milestone_name(self,data):
        """Enter milestone name"""
        try:
            # Try Excel locator first
            milestone_field = self.driver.find_element(*loc['Milestone name'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", milestone_field)
            sleep(1)
            milestone_field.clear()
            milestone_field.send_keys(data)
            print(f"✓ Milestone name '{data}' entered using Excel locator")
        except:
            # Fallback xpaths
            fallback_xpaths = [
                "//input[@placeholder='Milestone name']",
                "//input[@name='milestone']",
                "//input[@id='milestone']",
                "//input[contains(@class, 'milestone')]",
                "//input[@type='text']"
            ]
            
            for xpath in fallback_xpaths:
                try:
                    milestone_field = self.driver.find_element("xpath", xpath)
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", milestone_field)
                    sleep(1)
                    milestone_field.clear()
                    milestone_field.send_keys(data)
                    print(f"✓ Milestone name '{data}' entered using fallback: {xpath}")
                    break
                except:
                    continue

    def milestone_name_color(self):
        """Click on milestone color icon"""
        try:
            # Try Excel locator first
            color_icon = self.driver.find_element(*loc['Milestone name color'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", color_icon)
            sleep(1)
            color_icon.click()
            print("✓ Milestone color icon clicked using Excel locator")
        except:
            # Fallback xpaths
            fallback_xpaths = [
                "//input[@type='color']",
                "//div[contains(@class, 'color-picker')]",
                "//button[contains(@class, 'color')]",
                "//span[contains(@class, 'color')]",
                "//i[contains(@class, 'color')]",
                "//div[contains(@class, 'color')]//button",
                "//input[contains(@class, 'color')]"
            ]
            
            for xpath in fallback_xpaths:
                try:
                    color_icon = self.driver.find_element("xpath", xpath)
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", color_icon)
                    sleep(1)
                    color_icon.click()
                    print(f"✓ Milestone color icon clicked using fallback: {xpath}")
                    break
                except:
                    continue

    def cancel_button(self):
        self.driver.find_element(*loc['cancel button']).click()




    def generate_button(self):
        """Click on Generate button in Project Templates page"""
        try:
            # Try Excel locator first
            generate_btn = self.driver.find_element(*loc['Generate_button'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", generate_btn)
            sleep(1)
            generate_btn.click()
            print("✓ Generate button clicked using Excel locator")
        except:
            # Fallback xpaths
            fallback_xpaths = [
                "//button[contains(text(), 'Generate')]",
                "//button[text()='Generate']",
                "//button[@id='generate']",
                "//div[contains(@class, 'generate')]//button",
                "//button[contains(@class, 'generate')]"
            ]
            
            for xpath in fallback_xpaths:
                try:
                    generate_btn = self.driver.find_element("xpath", xpath)
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", generate_btn)
                    sleep(1)
                    generate_btn.click()
                    print(f"✓ Generate button clicked using fallback: {xpath}")
                    break
                except:
                    continue

    def search_template_box(self, template_name):
        """Enter template name in search box"""
        try:
            # Try Excel locator first
            search_box = self.driver.find_element(*loc['Search_template_box'])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", search_box)
            sleep(1)
            search_box.clear()
            search_box.send_keys(template_name)
            print(f"✓ Template name '{template_name}' entered using Excel locator")
        except:
            # Fallback xpaths
            fallback_xpaths = [
                "//input[@placeholder='Search']",
                "//input[@type='search']",
                "//input[contains(@placeholder, 'search')]",
                "//div[contains(@class, 'search')]//input",
                "//input[@name='search']",
                "//input[@id='search']"
            ]
            
            for xpath in fallback_xpaths:
                try:
                    search_box = self.driver.find_element("xpath", xpath)
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", search_box)
                    sleep(1)
                    search_box.clear()
                    search_box.send_keys(template_name)
                    print(f"✓ Template name '{template_name}' entered using fallback: {xpath}")
                    break
                except:
                    continue
