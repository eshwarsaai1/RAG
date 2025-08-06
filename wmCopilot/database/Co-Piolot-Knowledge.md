**WaveMaker Co-Piolot Knowlege**

WaveMaker is a low-code platform that enables rapid application development through various components such as **App**, **Page**, **Partial**, and **Prefab**. Below is an overview of these components, addressing their purpose, default functions, and usage examples.

---

## **1\. App**

**Why Use App?**

The **App** object serves as the global scope of a WaveMaker application, managing overall configurations, services, and shared resources.

**Purpose of the App Variable**

The `App` variable allows access to application-level properties and functions, facilitating interactions that affect the entire application.

**Default Functions Available in App**

Common functions associated with the `App` object include:

* **navigate**: Navigate between different pages.

* **login**: Handle user authentication.

* **logout**: Terminate user sessions.

* **invoke**: Call services or APIs.

**Example Code with Instructions**

To navigate to a different page programmatically:

App.navigate('PageName');

This command directs the application to the specified page.

---

## **2\. Page**

**Why Use Page?**

A **Page** represents a single screen or view within the application, containing widgets and logic specific to that view.

**Purpose of the Page Variable**

The `Page` variable provides access to the components and variables defined within that particular page, enabling localized control and interactions.

**Default Functions Available in Page**

Functions commonly used within the `Page` scope include:

* **onReady**: Execute code when the page is fully loaded.

* **subscribe**: Listen for events or variable changes.

* **invoke**: Call page-specific services or functions.

**Example Code with Instructions**

To execute a function when the page is ready:

Page.onReady \= function() {  
    // Your code here  
};

This ensures the enclosed code runs once the page has fully loaded.

---

## **3\. Partial**

**Why Use Partial?**

**Partials** are reusable sections of a page, allowing developers to create modular components that can be included in multiple pages.

**Purpose of the Partial Variable**

The `Partial` variable grants access to the components and logic within that specific partial, facilitating encapsulation and reuse.

**Default Functions Available in Partial**

Within a partial, you can utilize functions such as:

* **onLoad**: Trigger actions when the partial is loaded.

* **invoke**: Call functions or services specific to the partial.

**Example Code with Instructions**

To perform an action when the partial loads:

Partial.onLoad \= function() {  
    // Initialization code here  
};

This setup allows you to define behavior that executes upon the partial's loading.

---

## **4\. Prefab**

**Why Use Prefab?**

**Prefabs** are custom components or widgets that encapsulate specific functionality, which can be reused across different projects. They promote consistency and efficiency in development.

**Purpose of the Prefab Variable**

The `Prefab` variable provides access to the internal components and logic of the prefab, enabling customization and interaction with its functionalities.

**Default Functions Available in Prefab**

Functions typically available within a prefab include:

* **init**: Initialize the prefab's properties and state.

* **invoke**: Execute internal methods or services of the prefab.

**Example Code with Instructions**

To initialize a prefab with specific settings:

Prefab.init \= function() {  
    // Setup code here  
};

This function sets up the initial state and properties of the prefab when it is instantiated.

---

WaveMaker offers a comprehensive set of widgets to facilitate rapid application development. Below is an overview of some commonly used widgets, including their access methods, key properties, events, and practical scenarios.

In WaveMaker, widgets are categorized based on their purpose and usage within the application. Here's a breakdown of the **different types of widgets** available in WaveMaker:

---

### **🧩 1\. Data Widgets**

Widgets that display or capture data from the database or APIs.

* **Data Table**

* **List**

* **Live Form**

* **Live Filter**

* **Grid Layout**

* **Cards**

* **Tree**

* **Data Navigator**

🔹 **Use Case**: Displaying tabular data, capturing form input, filtering data from a database.

---

### **✍️ 2\. Form Widgets**

Widgets designed for collecting user input.

* **Text**

* **TextArea**

* **Select (Dropdown)**

* **RadioSet**

* **Checkbox**

* **Date Picker**

* **Time Picker**

* **Switch**

* **Slider**

* **File Upload**

* **Rating**

* **Color Picker**

* **Currency**

* **Number**

* **Email**

* **Password**

🔹 **Use Case**: Building forms for login, registration, data entry, etc.

---

### **🎨 3\. Layout Widgets**

Used to structure and organize the UI layout.

* **Container**

* **Panel**

* **Card**

* **Tabs**

* **Accordion**

* **Dialog (Popup)**

* **Wizard**

* **Grid**

* **Flex Layout**

* **Page Fragments (Partials)**

🔹 **Use Case**: Creating responsive layouts, organizing content in sections, popups, etc.

---

### **🎛️ 4\. Basic Widgets**

Fundamental UI elements used for display and interaction.

* **Label**

* **Button**

* **Anchor (Link)**

* **Image**

* **Icon**

* **Badge**

* **Chip**

* **Progress Bar**

* **Divider**

* **Container/Panel**

🔹 **Use Case**: Displaying static content, clickable actions, visual indicators.

---

### **📊 5\. Charts & Visualization Widgets**

Used for presenting data graphically.

* **Line Chart**

* **Bar Chart**

* **Pie Chart**

* **Donut Chart**

* **Area Chart**

* **Bubble Chart**

* **Gauge**

* **Timeseries Chart**

* **Funnel Chart**

* **Heat Map**

🔹 **Use Case**: Dashboards, data analytics, reporting tools.

---

### **🧠 6\. Advanced/Custom Widgets**

Provide advanced UI capabilities or allow for custom behavior.

* **RichText Editor**

* **Iframe**

* **HTML Widget**

* **Canvas**

* **Signature Pad**

* **Google Maps**

* **QR Code**

* **Custom Components (Prefab, Web Components)**

🔹 **Use Case**: Embedding custom code, advanced user interaction, reusable components.

---

### **🔗 7\. Navigation Widgets**

Used for building page navigation and routing.

* **Menu**

* **Breadcrumb**

* **Tabs (with navigation)**

* **Anchor Tags**

🔹 **Use Case**: Page routing, navigation menus, breadcrumb trails.

---

### **🔄 8\. Utility Widgets**

Used to add auxiliary or background behavior.

* **Spinner (Loading)**

* **Notifications**

* **Popover**

* **Tooltip**

* **Event Handler (onLoad, onClick, etc.)**

🔹 **Use Case**: Enhance UX with loading states, tooltips, alerts, and other feedback mechanisms.

---

Would you like a table of common widgets with their events, properties, and usage examples too?

Certainly\! Integrating WaveMaker form widgets with JavaScript allows for enhanced interactivity and customization. Below is a detailed guide on how to access and manipulate form widgets' properties, methods, and events using JavaScript, along with syntax examples.

---

## **Accessing Widgets via JavaScript**

In WaveMaker, each widget can be accessed and controlled through JavaScript using the `Page.Widgets` object. This object provides a reference to all widgets on the page, allowing you to interact with them programmatically.

**Syntax:**

var widgetInstance \= Page.Widgets.widgetName;

* `widgetInstance`: Reference to the widget.

* `widgetName`: The **name** assigned to the widget in the properties panel.

**Example:**

Assuming you have a **Text** widget named `usernameInput`:

var usernameWidget \= Page.Widgets.usernameInput;

---

## **Common Form Widgets: Properties, Methods, and Events**

Below is an overview of common form widgets, their key properties, methods, events, and examples of how to integrate them with JavaScript.

### **1\. Text Widget**

**Purpose:**

Allows users to input single-line text data.

**Key Properties:**

* `datavalue`: The current value of the text input.

* `placeholder`: Text displayed when the input is empty.

* `readonly`: Boolean indicating if the input is read-only.

**Common Methods:**

* `focus()`: Sets focus to the text input.

* `blur()`: Removes focus from the text input.

**Common Events:**

* `onChange`: Triggered when the text value changes.

* `onFocus`: Triggered when the text input gains focus.

* `onBlur`: Triggered when the text input loses focus.

**JavaScript Integration Example:**

// Access the text widget

var usernameWidget \= Page.Widgets.usernameInput;

// Set a value programmatically

usernameWidget.datavalue \= "JohnDoe";

// Add an onChange event listener

usernameWidget.onChange \= function($event) {

    console.log("Username changed to: " \+ usernameWidget.datavalue);

};

---

### **2\. Select (Dropdown) Widget**

**Purpose:**

Provides a dropdown list for users to select a single option.

**Key Properties:**

* `dataset`: Array of options to display in the dropdown.

* `datavalue`: The currently selected value.

* `displayfield`: The field from the dataset to display.

* `datafield`: The field from the dataset to use as the value.

**Common Methods:**

* `select(value)`: Selects an option by its value.

* `clear()`: Clears the current selection.

**Common Events:**

* `onChange`: Triggered when the selected option changes.

**JavaScript Integration Example:**

// Access the select widget

var countrySelect \= Page.Widgets.countryDropdown;

// Set the dataset programmatically

countrySelect.dataset \= \[

    { name: "United States", code: "US" },

    { name: "Canada", code: "CA" },

    { name: "Mexico", code: "MX" }

\];

// Set the display and data fields

countrySelect.displayfield \= "name";

countrySelect.datafield \= "code";

// Add an onChange event listener

countrySelect.onChange \= function($event) {

    console.log("Selected country code: " \+ countrySelect.datavalue);

};

---

### **3\. CheckboxSet Widget**

**Purpose:**

Allows users to select multiple options from a set of checkboxes.

**Key Properties:**

* `dataset`: Array of options for the checkboxes.

* `datavalue`: Array of currently selected values.

* `displayfield`: The field from the dataset to display.

* `datafield`: The field from the dataset to use as the value.

**Common Methods:**

* `selectAll()`: Selects all checkboxes.

* `clear()`: Clears all selections.

**Common Events:**

* `onChange`: Triggered when the selection changes.

**JavaScript Integration Example:**

// Access the checkboxset widget

var interestsCheckbox \= Page.Widgets.interestsCheckboxSet;

// Set the dataset programmatically

interestsCheckbox.dataset \= \[

    { interest: "Sports", id: 1 },

    { interest: "Music", id: 2 },

    { interest: "Travel", id: 3 }

\];

// Set the display and data fields

interestsCheckbox.displayfield \= "interest";

interestsCheckbox.datafield \= "id";

// Add an onChange event listener

interestsCheckbox.onChange \= function($event) {

    console.log("Selected interests: " \+ interestsCheckbox.datavalue.join(", "));

};

---

### **4\. Date Picker Widget**

**Purpose:**

Allows users to select a date from a calendar interface.

**Key Properties:**

* `datavalue`: The currently selected date.

* `dateformat`: The format in which the date is displayed.

* `mindate`: The minimum selectable date.

* `maxdate`: The maximum selectable date.

**Common Methods:**

* `open()`: Opens the date picker.

* `close()`: Closes the date picker.

**Common Events:**

* `onChange`: Triggered when the date value changes.

**JavaScript Integration Example:**

Sure\! Here's the continuation of the **Form Widgets** in **WaveMaker**, with details on **purpose**, **properties**, **methods**, **events**, and **JavaScript integration** examples:

---

## **5\. Time Picker Widget**

### **Purpose:**

Allows users to select a time from a visual time selector.

### **When to Use:**

Use it in scheduling, appointments, or when time input is needed.

### **Key Properties:**

* `datavalue`: The selected time value (as `Date` or `String`, depending on format).

* `timeformat`: Format for displaying time (e.g., `"HH:mm"` for 24hr, `"hh:mm a"` for 12hr).

* `step`: Interval (in minutes) between time options.

### **Methods:**

* `open()`: Opens the time picker.

* `close()`: Closes the time picker.

### **Events:**

* `onChange`: Triggered when the selected time changes.

### **Example:**

var timePicker \= Page.Widgets.timeInput;

// Set value programmatically

timePicker.datavalue \= "15:30";

// Set time format

timePicker.timeformat \= "HH:mm";

// Event handler

timePicker.onChange \= function($event) {

  console.log("Time selected: " \+ timePicker.datavalue);

};

---

## **6\. Switch Widget**

### **Purpose:**

Used for binary toggle (true/false or on/off).

### **When to Use:**

Ideal for settings or preferences (e.g., notifications on/off).

### **Key Properties:**

* `datavalue`: Boolean (`true` or `false`) representing current state.

* `caption`: Label for the switch.

### **Methods:**

* `toggle()`: Switches between `true` and `false`.

### **Events:**

* `onChange`: Triggered when switch state changes.

### **Example:**

var notifSwitch \= Page.Widgets.notificationToggle;

// Read value

console.log("Notifications enabled: ", notifSwitch.datavalue);

// Set value

notifSwitch.datavalue \= true;

// Toggle

notifSwitch.toggle();

// Event binding

notifSwitch.onChange \= function($event) {

  console.log("Switch changed: " \+ notifSwitch.datavalue);

};

---

## **7\. Slider Widget**

### **Purpose:**

Used to pick a numeric value from a range using a sliding bar.

### **When to Use:**

Use for ranges like volume, rating, etc.

### **Key Properties:**

* `minvalue`: Minimum value (default: `0`)

* `maxvalue`: Maximum value (default: `100`)

* `step`: Step size between values

* `datavalue`: The selected numeric value

### **Methods:**

* Set `datavalue` to update programmatically

### **Events:**

* `onChange`: Triggered when value changes

### **Example:**

var volumeSlider \= Page.Widgets.volumeControl;

// Set value

volumeSlider.datavalue \= 50;

// Event

volumeSlider.onChange \= function($event) {

  console.log("Volume set to: " \+ volumeSlider.datavalue);

};

---

## **8\. File Upload Widget**

### **Purpose:**

Allows users to upload one or more files.

### **When to Use:**

Use to let users upload documents, images, etc.

### **Key Properties:**

* `multiplefiles`: Allows selection of multiple files (Boolean)

* `uploadpath`: Server directory path to store files

* `datavalue`: List of uploaded files

* `showpreview`: Show image/file preview after upload

### **Methods:**

* `uploadFiles()`: Manually trigger upload

* `clear()`: Clear selected files

### **Events:**

* `onUpload`: Called when upload completes

* `onSelect`: Called when files are selected

### **Example:**

var fileUploader \= Page.Widgets.resumeUpload;

// Trigger upload manually

fileUploader.uploadFiles();

// Event binding

fileUploader.onUpload \= function($event) {

  console.log("Upload finished: ", fileUploader.datavalue);

};

---

## **9\. Signature Pad Widget**

### **Purpose:**

Capture a user’s signature input using a touch or mouse interface.

### **When to Use:**

Use in forms requiring user consent, agreements, or signatures.

### **Key Properties:**

* `datavalue`: Base64-encoded image of the signature

* `readonly`: Prevents changes to signature

* `width`, `height`: Canvas size for signature pad

### **Methods:**

* `clear()`: Clears the signature pad

* `getSignature()`: Returns signature image (Base64)

* `loadSignature(data)`: Load a pre-captured signature

### **Events:**

* `onSignatureChange`: Triggered when user signs

### **Example:**

var signaturePad \= Page.Widgets.userSignature;

// Clear signature

signaturePad.clear();

// Get current signature

var imageData \= signaturePad.getSignature();

console.log("Signature base64: ", imageData);

// Load existing signature

signaturePad.loadSignature(imageData);

Absolutely\! Let's now dive into **Layout-Specific Widgets** in WaveMaker — these are essential for structuring your app’s UI in a responsive and user-friendly way.

---

## **🌐 Layout Widgets in WaveMaker**

Layout widgets help you group, arrange, and organize other widgets on a page. They play a critical role in building responsive, intuitive user interfaces.

---

### **1\. Panel Widget**

#### **Purpose:**

A container to group related widgets. It supports header, body, and footer sections.

#### **When to Use:**

Use when you need to create a titled block, logical grouping, or collapsible section.

#### **Key Properties:**

* `title`: Text shown in the header

* `iconclass`: Icon shown in the header

* `collapsible`: Enables collapsing

* `expanded`: Initial expanded state

* `show`: Visibility of the panel

#### **Methods:**

* `collapse()`: Collapse the panel

* `expand()`: Expand the panel

* `toggle()`: Toggle between collapse/expand

#### **Events:**

* `onCollapse`

* `onExpand`

#### **Example:**

var panel \= Page.Widgets.userDetailsPanel;

// Collapse the panel  
panel.collapse();

// Expand it again  
panel.expand();

// Toggle visibility  
panel.show \= false;

---

### **2\. Form Widget**

#### **Purpose:**

Used to group input fields and support validations and form submissions.

#### **When to Use:**

Use when creating forms for data entry or updates.

#### **Key Properties:**

* `dataset`: Binds form to an entity or variable

* `captionposition`: Top, left, or none

* `readonly`: Sets the form to read-only

#### **Methods:**

* `reset()`: Resets the form fields

* `isValid()`: Returns `true` if form is valid

* `validate()`: Triggers validation manually

#### **Events:**

* `onSubmit`

* `onReset`

* `onValidate`

#### **Example:**

var form \= Page.Widgets.customerForm;

// Validate the form  
if (form.isValid()) {  
  console.log("Form is valid\!");  
} else {  
  console.log("Please fix the errors");  
}

// Reset the form  
form.reset();

---

### **3\. Tabs Widget**

#### **Purpose:**

Organizes content into multiple tabs, improving navigation.

#### **When to Use:**

Use to break long forms or content into logical steps or sections.

#### **Key Properties:**

* `dataset`: Dynamic tab list

* `selectedtabindex`: Index of the currently active tab

* `tabposition`: Top, bottom, left, right

#### **Methods:**

* `selectTab(index)`: Activates a tab by index

#### **Events:**

* `onSelect`: Triggered when a tab is selected

#### **Example:**

var tabs \= Page.Widgets.profileTabs;

// Go to second tab  
tabs.selectTab(1);

// Check which tab is active  
console.log("Current tab index:", tabs.selectedtabindex);

---

### **4\. Accordion Widget**

#### **Purpose:**

A vertical set of expandable/collapsible panels.

#### **When to Use:**

Use when screen space is limited and only one section needs to be open at a time.

#### **Key Properties:**

* `collapsible`: Whether each panel is collapsible

* `dataset`: Dynamic list of accordion panels

* `selecteditem`: Currently expanded item

#### **Methods:**

* `expand(index)`

* `collapse(index)`

#### **Events:**

* `onSelect`

#### **Example:**

var accordion \= Page.Widgets.helpAccordion;

// Expand first section  
accordion.expand(0);

// Collapse second section  
accordion.collapse(1);

---

### **5\. Container / Layout Grid / Columns**

#### **Purpose:**

Used for responsive layout structure, especially in mobile-friendly UIs.

#### **When to Use:**

Use when designing layouts that need columns or rows.

#### **Key Properties:**

* `columns`: Number of columns

* `xs, sm, md, lg`: Responsive column span sizes

#### **How to Use:**

You typically use layout grid inside a page or panel, then place widgets inside rows/columns.

#### **No methods/events since it's structural.**

---

### **Summary Table (Cheat Sheet):**

| Widget | Use Case | Methods | Events |
| ----- | ----- | ----- | ----- |
| Panel | Grouping \+ collapsible sections | `collapse()`, `expand()` | `onCollapse` |
| Form | Data input \+ validation | `reset()`, `isValid()` | `onSubmit` |
| Tabs | Switchable views | `selectTab(index)` | `onSelect` |
| Accordion | Expand/collapse vertical stack | `expand(index)` | `onSelect` |
| Container | Responsive layout | – | – |

Great\! Let's dive into **Data Widgets** in WaveMaker — these widgets are designed to **display**, **interact with**, and **manipulate** backend or local data sources like APIs, database entities, or variables.

---

## **📊 WaveMaker Data Widgets**

---

### **1\. List Widget**

#### **✅ Purpose:**

Displays a list of items (text, images, or custom content) vertically or horizontally.

#### **🕰️ When to Use:**

Use when you want to show a scrollable list of data, such as users, products, or messages.

#### **🔧 Key Properties:**

* `dataset`: Binds to an array of data (e.g., `[{}, {}, ...]`)

* `template`: UI layout used for each item

* `itemclass`: Custom styling class for each item

#### **⚙️ Methods:**

* `.refresh()`: Re-fetches data if bound to a live variable

#### **🎯 Events:**

* `onClick`: Triggered when an item is clicked

* `onSwipeLeft`, `onSwipeRight`: For mobile swipes

#### **🔤 Example (JavaScript):**

var userList \= Page.Widgets.userList;

// Programmatically access selected item

userList.onClick \= function($event, widget, item) {

  console.log("User clicked:", item);

};

// Refresh the list if it's bound to a variable

userList.refresh();

---

### **2\. Data Table Widget**

#### **✅ Purpose:**

Displays tabular data with pagination, sorting, filtering, and inline actions.

#### **🕰️ When to Use:**

Use when structured, row-based data is required, like admin dashboards or reports.

#### **🔧 Key Properties:**

* `dataset`: Data to be shown

* `columns`: Fields/attributes to display

* `pagesize`: Number of rows per page

* `selectionlimit`: Number of rows user can select

* `searchlabel`: Enables quick search

#### **⚙️ Methods:**

* `filterData(query)`: Filters rows with query

* `selectAll()`, `clearSelection()`: Selection controls

* `refresh()`: Re-fetches bound data

#### **🎯 Events:**

* `onRowSelect`: When user clicks/selects a row

* `onBeforeRowRender`: Customize row before display

#### **🔤 Example:**

var table \= Page.Widgets.employeeTable;

table.onRowSelect \= function($event, widget, rowData) {

  console.log("Selected employee:", rowData);

};

table.filterData("status \= 'Active'");

---

### **3\. LiveForm Widget**

#### **✅ Purpose:**

Creates a form for **create**, **read**, **update**, and **delete (CRUD)** operations directly bound to a live data source.

#### **🕰️ When to Use:**

Use when you want auto-generated CRUD functionality for an entity or service.

#### **🔧 Key Properties:**

* `dataset`: Entity or API record to bind

* `readonly`: Makes form non-editable

* `operation`: `insert`, `update`, `delete`

#### **⚙️ Methods:**

* `save()`: Saves form data

* `reset()`: Clears the form

* `isValid()`: Returns form validation status

#### **🎯 Events:**

* `onSuccess`: After successful save

* `onError`: If save fails

* `onSubmit`: On submit click

#### **🔤 Example:**

var liveForm \= Page.Widgets.employeeForm;

// Submit manually

if (liveForm.isValid()) {

  liveForm.save();

}

// Listen to save result

liveForm.onSuccess \= function($event) {

  console.log("Employee saved\!");

};

---

### **4\. LiveList Widget**

#### **✅ Purpose:**

Auto-fetches data from an entity and displays it in a list format with pagination and filtering.

#### **🕰️ When to Use:**

Best when you need server-driven data listing with auto-fetching capabilities.

#### **🔧 Key Properties:**

* `entity`: Bound entity (e.g., `Employee`)

* `filter`: Server-side filtering query

* `orderby`: Sort order

* `itemsperpage`: Number of items per page

#### **⚙️ Methods:**

* `loadMore()`: Load next set of records

* `reload()`: Refresh the list

#### **🎯 Events:**

* `onItemClick`

* `onLoad`: Called when data is loaded

#### **🔤 Example:**

var liveList \= Page.Widgets.orderList;

// Reload data

liveList.reload();

// Handle click

liveList.onItemClick \= function($event, widget, item) {

  console.log("Order clicked:", item);

};

---

### **5\. Data Navigator Widget**

#### **✅ Purpose:**

Used with Data Table, LiveList, or List widgets for pagination and navigation.

#### **🕰️ When to Use:**

Use it when your data source supports pagination, and users need to navigate through pages.

#### **🔧 Key Properties:**

* `targetwidget`: Bind to the widget you want to navigate (e.g., table or list)

* `pagesize`: Number of items per page

#### **⚙️ Methods:**

* `goToPage(n)`

* `nextPage()`, `prevPage()`

#### **🎯 Events:**

* `onPageChange`

#### **🔤 Example:**

var navigator \= Page.Widgets.userTableNavigator;

// Go to page 2

navigator.goToPage(2);

---

### **✅ Summary Table**

| Widget | Purpose | Methods | Events |
| ----- | ----- | ----- | ----- |
| List | Display items in scrollable format | `refresh()` | `onClick` |
| Data Table | Show tabular records with controls | `filterData()`, `refresh()` | `onRowSelect` |
| LiveForm | Auto CRUD form for data | `save()`, `reset()` | `onSuccess`, `onSubmit` |
| LiveList | Server-driven list view | `reload()`, `loadMore()` | `onItemClick` |
| Data Navigator | Control pagination | `goToPage()`, `nextPage()` | `onPageChange` |

---

