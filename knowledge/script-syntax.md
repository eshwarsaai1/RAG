---
title: "Accessing Elements via JavaScript"
id: "accessing-elements-via-javascript"
sidebar_label: "JavaScript Access"
---
---

A **Page** in WaveMaker application consists of Markup, Script & CSS files. In this document, we will go through the various functions/methods that are available in the script file. We will see how these methods can be created and modified.

**Page script** can be accessed from the script tab on your project workspace. Using JavaScript, the functionality of your project can be enhanced. The various methods and properties associated with each of the Studio elements can be found in the [API Documentation](https://www.wavemakeronline.com/app-runtime/latest/docs/index.html).

## Page Lifecycle

When a Page is created, it has a single context object (singleton instance) called "**Page**" in the JavaScript. You can attach lifecycle methods, events, and callbacks to this object. When a new page is created it creates the "**onReady**" lifecycle methods where you can write the code to be invoked after the page is rendered completely.

There are two more singleton instances used in the platform named "**Partial**" & "**Prefab**" which are used in Partial pages and Prefab page respectively.

:::note
_onPageReady _function has been deprecated since 10.0 release, use Page.onReady instead.
:::

[![](/learn/assets/pageScript.png)](/learn/assets/pageScript.png)

In the following sections, we will be seeing how each element of the project can be accessed using the Script.

## Widget Lifecycle

For every Widget, there are a set of lifecycle methods and event callbacks that can be accessed from the JavaScript.

The events can be accessed from the properties panel for the specific Widget and assigned to a JavaScript or any other actions. JavaScript can be written from the Script tab, as per the app requirements. For example, to display an alert message on click of a button, the following would be the code:

```
Page.button1Click = function($event, widget) {
    alert("Hello")
};
```
For Widget Life Cycle Methods usage examples refer to the specific [Widget Documentation](/learn/app-development/widgets/widget-library/).

## Custom Methods

You can write your own custom functionality and access the methods from anywhere in the page.

```
Page.myMethod = function(parameters) {
// your code here
};
```

## App Variables

Variables created with Owner set to App can be accessed from all Pages, Partials, and Prefabs
```
App.Variables.<variable-name>.<fields/methods>
```

## Accessing the Page/Partial/Prefab Widgets and Variables

The Widgets and Variables of a page can be accessed through the page script. The widgets and variables operate within the scope they are created in. Additionally, the widgets and variables defined in a Page can be accessed within the partial pages and vice versa.

The Widgets and Variables of a page can be accessed through the page script. They are exposed as 'Widgets' and 'Variables' properties in the respective page scope. 

To access variables and widgets of a page named "Main" use following scripts in Main page controller:

```
/** to set "caption" property of a label widget (eg 'label1') **/
Page.Widgets.label1.caption = "New Caption";
/** to change a variable (eg 'userInfoVariable') dataSet property, use the script: **/
Page.Variables.userInfoVariable.dataSet = {dataValue": "new value"};
```

:::note
Replace Page with Partial or Prefab when working with in Partial or Prefab, respectively.
:::

## App Level Access

As with the Pages, App lifecycle events and variables can be accessed from the _app.js_ file. This file can be accessed from the File Explorer. 

[![](/learn/assets/appJS.png)](/learn/assets/appJS.png) 

The following methods are available:

- **onAppVariablesReady** - this refers to the Variables created with App as Owner.  Variables can be accessed through 'App.Variables' property: e.g. App.Variables.staticVariable1.getData()
- **onSessionTimeout** - perform any action on session timeout here, e.g clearing some data, etc
- **onPageReady** - This application level callback function will be invoked after the invocation of PAGE level onPageReady function
- **onServiceError** - This application level callback function will be invoked after a Variable receives an error from the target service. Use this function to write common error handling logic across the application



## Scope of Variables

Variables and Actions can be classified into two based on the scope of the Variable. The two types of variables are - **Application** and **Page** level variables. While both these types reside at the _client side_, the _application level_ variables share the data across multiple pages, whereas _Page level_ variables share the data within the page where they have been declared/created. Whenever you are switching from one page to another, all the previous page level variables are destroyed.  


:::note
It is advised to have unique names for any variable to avoid confusion. Whenever you try to create or rename a variable WaveMaker will throw an error if another variable of the same name exists either within the page or at the app level.
:::

## How it works

Variables function by invoking the associated REST APIs on the server-side, invoking the client-side JavaScript events that are associated or bound by configuration, after the response is obtained. Variables play a significant role in binding the UI and the backend services layer together through configuration and events, eliminating the necessity to write a lot of code.

Variables can be represented using a block with 3 faces, as in the picture below, representing the APIs invoked, events processed and the Model or Entity objects returned by the APIs.

[![](/learn/assets/var_representation.png)](/learn/assets/var_representation.png)

## Variable Types
---
Variables can be categorized based on the target action:

|No.|Variable Types|See|
|---|---|---|
|1.|**Database CRUD** | [Database CRUD](/learn/app-development/variables/database-crud/) |
|2.|**APIs** |- [Database APIs](/learn/app-development/variables/database-apis/)  - [Web Services](/learn/app-development/variables/web-service/)  - [Java Services](/learn/app-development/variables/java-services/)   - [Security Services](/learn/app-development/variables/security-service/)|
|3.|**Other Services**|- [Model Variable](/learn/app-development/variables/model-variable/)   - [Device Variable](/learn/app-development/variables/device-variables/)|


## 1. Database CRUD
---
The basic insert, read, update and delete operations on an imported database entities can be performed using the default CRUD APIs generated at the time of import by the platform. For more information, see [Database CRUD](/learn/app-development/variables/database-crud/).



## 2. APIs
---
Variables can be created to be based upon the various APIs exposed by the services integrated within the app. These can be further classified as as following. 

### Database APIs
Database import generates several APIs for functionalities like Count, Filter, Get by field name, Get associated table data etc. apart from the default CRUD APIs and can be used for more control over the database. These Database APIs also include those corresponding to Queries and Procedures created within the data model. For more information, see [Database APIs](/learn/app-development/variables/database-apis/).

### Web Services
Variable can be created to access the APIs exposed by the imported web service. For more information, see [Web Services](/learn/app-development/variables/web-service/).

### Java Services
For every Java Service created within WaveMaker, its REST API contract is auto-generated and the same can be accessed through a Variable. For more information, see [Java Services](/learn/app-development/variables/java-services/). 

### Security Services
In case security is enabled for the app, you have access to various security-related data. For more information, see [Security Services](/learn/app-development/variables/security-service/).

## 3. Other Services
---

### Model Variable
To store data on the client side. For more information, see [Model Variable](/learn/app-development/variables/model-variable/).

### Device Variable
For Mobile Apps, the various device information can be used to access the respective devices like camera, contacts, and more. For more information, see [Device Variable](/learn/app-development/variables/device-variables/).



---
Introduction to Actions in WaveMaker. Learn how to implement actions. 

--- 

Variables and Actions form the glue between the frontend UI and the backend services. Variables provide data integration for the widgets, while Actions implement the business logic, rules and data flows. For more information about creating variables, see [Variables](/learn/app-development/variables/variables).

Actions are the tasks performed such as invoking a backend API, database CRUD operation or navigating to another page etc. when a UI event occurs. Events could be either user-initiated or can occur as a result of another task being performed.

## Action Types

Actions can be categorized based on the triggering event:

|No. | Action Types | Description |
|---|---|---|
|1. | **[Navigation](/learn/app-development/variables/navigation-action/)** |To pass control from one page to another passing data if needed. | 
|2.|**[Login](/learn/app-development/variables/login-action/)** |To trigger at the time of user login.|
|3.|**[Logout](/learn/app-development/variables/logout-action/)** |To trigger at the time of user logout. |
|4.|**[Timer](/learn/app-development/variables/timer-action/)** | To trigger an action based on time interval.|
|5.|**[Notification](/learn/app-development/variables/notification-action/)** | To alert the user of any information. |

## Error Handling

WaveMaker Variables dealing with external services like Web, Database etc. may not always return with a successful response. Sometimes the Variable call may fail due to various reasons like server validation, request timeout, etc. To gracefully handle such scenarios, a default **Notification Action** (_toaster target_) named _appNotification_ is created in the app. By default, all Variables invoke this action on error response from the target service. This enables the app has a central point of error handling. 

The default appNotification Action can further be customized as per requirement. For example, if you want the app to display errors in an alert dialog, the appNotification action can be changed to alert type. To suppress the default error handling, simply delete the appNotification action. For more information, see [Error handling](/learn/how-tos/error-handling-wavemaker-app/).



---
Introducing Variable Events. Learn how it works in WaveMaker.

---

During the life cycle of a Variable, a set of events are emitted by the Variable, thus giving you the option to control the behavior of the Variable such as input data validations, data processing, success/error handling, etc.

:::note
To learn the life cycle of a variable, see [Events](/learn/app-development/variables/events-overview).
:::

You can set each of these events to trigger an action like Javascript, another variable, navigation or notification calls or a combination of these.

Based on the application needs, a component can be assigned to these events like calling another Service/Live Variable, or a Call Variable for notification, or a JavaScript function for custom logic, etc.

A typical event flow when a variable is used to update data would be:


:::important
The onBeforeUpdate event in the above diagram differs based upon the type of variable as explained in the table below. It is:

- onBeforeListRecords for Database CRUD Variable with READ operation
- onBeforeUpdateRecord for Database CRUD Variable with UPDATE operation
- onBeforeInsertRecord for Database CRUD Variable with INSERT operation
- onBeforeDeleteRecord for Database CRUD Variable with DELETE operation
- onBeforeUpdate for all types of variables except Database CRUD Variable
:::

| Events | Description |
| --- | --- |
| **onCanUpdate** | This event is called as soon as the variable is ready to be triggered to hit the target service. |
| **onBeforeListRecords** (for READ operation of Database CRUD variable) | This event is called just before the variable is triggered to hit the target service. “dataFilter” contains an object based on the filter criteria set (that appear under the “Filter Criteria” tab of Variable definition dialog). Each criteria contains the following information - Field Name, Condition, and Value. You can retrieve the criteria using the following method: dataFilter.getCriteria(“field-name”) and make any changes. Allowed actions on the criteria are:  - Retrieve/Validate data of a particular field.   - Change the value of a particular field.  |

### Example 1: Filter 
Change filter criteria as per your use case.

```
Page.HrdbEmployeeDataonBeforeListRecords = function(variable, dataFilter, options) {
    // Validate or retrieve the data of a particular field
    if (dataFilter.getCriteria("jobtitle")[0].value == "Product Manager") {
       return true;
     } else {
    //Change value of a field
     dataFilter.getCriteria("jobtitle")[0].value = "Product Manager";
    }
  };
};
```

### Example 2: Stop execution

```
Page.HrdbEmployeeDataonBeforeListRecords = function(variable, dataFilter, options) {
    // Validate or retrieve the data of a particular field
    if (dataFilter.getCriteria("deptId")[0].value == 1) {
       return false;
     } else {
    //Change value of a field
     dataFilter.getCriteria("deptId")[0].value = 3;
    }
  };
};
```
| Events | Description |
| --- | --- |
| For Database CRUD Variables  |
|**onBeforeUpdateRecord** (for Update operation)   **onBeforeInsertRecord** (for Insert operation)   **onBeforeDeleteRecord** (for Delete operation) | These events are called just before the variable is triggered to hit the target service. “inputData” contains an object having key-value pairs of input fields (that appear under the “Data” tab of Variable definition dialog). The call to the target service from the variable can be prevented by assigning a JavaScript function to this event and returning false from this function. If input data needs modification or validation, it should be done at this place. |

### Example 1
Input data can be modified by simply modifying the “inputData” parameter passed to the function. Please note, calling setInput on the Variable from this event is not valid. “inputData” param should directly be modified.

```
Page.empInsertonBeforeInsertRecord = function(variable, inputData, options) {
    // append/modify fields in the current input data
    inputData.firstname = "Steve";
    inputData.lastname = "Rogers";
};
``` 

### Example 2
Input data can also be modified by returning a new set of input data (object having key-value pair of input data)
```
Page.empInsertonBeforeInsertRecord = function(variable, inputData, options) {
    // return a new set of input data (old one is discarded)
    var new_data = {
        "firstname": "Steve",
        "lastname": "Rogers"
    };
    return new_data;
};
```

### Example 3
If the call to the target service is to be blocked due to any validation failure, return false
```
Page.empInsertonBeforeInsertRecord= function(variable, inputData, options) {
    // Validation Check for mandatory input fields
    // example, block the call if input data does not have fields 'firstname' or 'lastname'
    if (!inputData.firstname || !inputData.lastname) {
        return false;
    }
};
```

| Events | Description |
| --- | --- |
| For all Variables |All Variables, except Database Crud Variables. |
| **onBeforeUpdate** | These events are called just before the variable is triggered to hit the target service. “inputData” contains an object having key-value pairs of input fields (that appear under the “Data” tab of Variable definition dialog). The call to the target service from the variable can be prevented by assigning a JavaScript function to this event and returning false from this function. If input data needs modification or validation, it should be done at this place. |
 

### Example 1
Input data can be modified by simply modifying the “inputData” parameter passed to the function. Please note, calling setInput on the Variable from this event is not valid. “inputData” param should directly be modified.
```
Page.MyJavaServiceVariableonBeforeUpdateRecord = function(variable, inputData, options) {
    // append/modify fields in the current input data
    inputData.firstname = "Steve";
    inputData.lastname = "Rogers";
};
```

### Example 2
Input data can also be modified by returning a new set of input data (object having key-value pair of input data)
```
Page.MyJavaServiceVariableonBeforeUpdate = function(variable, inputData, options) {
    // return a new set of input data (old one is discarded)
    var new_data = {
        "firstname": "Steve",
        "lastname": "Rogers"
    };
    return new_data;
};
```

### Example 3
If the call to the target service is to be blocked due to any validation failure, return false
```
Page.MyJavaServiceVariableonBeforeUpdate = function(variable, inputData, options) {
    // Validation Check for mandatory input fields
    // example, block the call if input data does not have fields 'firstname' or 'lastname'
    if (!inputData.firstname || !inputData.lastname) {
        return false;
    }
};
```
| Events | Description |
| --- | --- |
| **onResult** | This event is triggered as soon as the variable receives a response from the target service. onResult is called whether or not there was an error generated. An additional last argument as the “operation-name” that holds the invoked operation is present for Database CRUD Variables. |
| **onBeforeDatasetReady** | This event is triggered just before the variable's dataSet property is updated with the data received from the target service (after onResult). This event handler gives you the opportunity to manipulate the data before your variable’s dataSet property is assigned this value. If you want to add rows to a Grid or List or Select, this is a good way to add in extra items into your results before your variable is set and your widget is updated. The new data can be returned from here in order to update the Variable’s dataSet. |
| **Usage Examples** | |
| | Example 1: “data” is the response received from the target service. This event gives a chance to process this data before it is assigned to the Variable’s “dataSet” property. Please note, calling setData on the Variable from this event is not valid. Modified “data” should be returned from this event. |
```
Page.HrdbEmployeeDataonBeforeDatasetReady = function(variable, data) {
    // the data has 'firstname' and 'lastname'
    // add a new field 'fullname' into the data
    var new_data = [];
    if (data && data.length) {
        data.forEach(function(datum) {
            datum.fullname = datum.firstname + " " + datum.lastname;
            new_data.push(datum);
        });

        return new_data;
    }
};
```
| | |
| --- | --- |
| **onSuccess** | Allows you to trigger an action when the Variable has completed its life cycle. Any component bound to the resultant dataSet of this Variable will be updated just before this event is triggered. So, If you want to trigger another Variable which is dependent on the dataSet of this Variable, the Variable should be triggered by this event. An additional last argument as the “operation-name” that holds the invoked operation is present for Database CRUD Variables. |
| **onError** | This event is called if there is an error generated during the Service call. An additional last argument as the “operation-name” that holds the invoked operation is present for Database CRUD Variables. |

:::note
WaveMaker supports binding multiple actions to a given event, i.e. a given event can trigger multiple actions.
:::

## Methods

Few Methods are exposed on Variables which can be used for achieving more control and accessing extra functionality. The methods differ based on the type of Variable, see the respective Variable document for the detailed listing.
