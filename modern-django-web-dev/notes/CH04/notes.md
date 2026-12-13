# Chapter 04 - Django Templates

Templates are the presentation layer of a Django web app. Since Django is a data-driven web framework, its elaborate template mechanism makes it very easy to merge the data from sources such as databases with the static HTML to generate dynamic web pages.

**Topics**

- [ ] Template object
- [ ] `render()` function
- [ ] Template context
- [ ] Template variables
- [ ] Tags
- [ ] Form templates
- [ ] Class-based views
- [ ] Generic views
- [ ] Static views
- [ ] Template inheritance

## Template Object

In the context of a web framework such as Django, a template is essentially a web page, with its static HTML content intermittently populated with template markups.

- Django uses Django Template Language (DTL) for this which essentially defines a set of symbols and keywords that are used in a template web page.
- the template engine then reads the template code, interprets the tags in it, and replaces them with the corresponding data from the context provided.

![Template engine](image.png)

The templating mechanism is controlled by certain params set in the `settings` module (`settings.py`). 

- the TEMPLATES section sets the choice of template backend, the location of templates, etc.

By default, Django uses the Django Template Engine for template processing. its functionality is provided in the `DjangoTemplate` class. 

- this class is defined in the `django.template.backends.django` module. 

The DIRS parameter is a list of directories where we put our templates i.e., web pages.

> NB: if we want Django to search for the templates in multiple directories, we put them in the order of preference. by default, it's an empty list, but the convention is to use the templates directory under the `BASE_DIR` i.e., the parent project folder.

The view function formulates an `HttpResponse` from a Python string that may have various HTML tags, to be returned to the user e.g.,

```python
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h2>Hello, World.</h2>")
```

To render the Hello message that contains a name passed as an argument to the view function such as Hello John, we use Python's string substitution methods such as `f-string` or `format()` function to insert the name argument and then return the response. example:

```python
def user(request, name):
    return HttpResponse(f"<h2>Hello, {name}.</h2>")
```

**NOTE**: from the above example, passing a lengthy string that represents a hard-coded HTML string is not feasible. ideally, we want a separately constructed web pages to be used by the view function to formulate its response.

- the Template object performs precisely this taks. Django loads the given web page by invoking the `get_template()` method of the `django.loader` class to obtain the Template object.

```python
template=loader.get_template("index.html")
```

**How do we now render the template??**

- we use the `render()` method of the Template object. this method returns a string with the context data substituted at the appropriate placeholders in the HTML script. 

```python
string = template.render(context, request)
```

Our modified function:


```python
def index(request):
    template=loader.get_template("index.html")
    context = {}
    return HttpResponse(template.render(context, request))
```

**render() Function**

Shortcut for rendering a template. 

- pass an HTTP request object and the template web page as the mandatory arguments.

```python
render(request, template_page)
```

```python
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')
```

- NB: we can also pass the context data as a Python dictionary object, the `content_type` of the response (which is text/html by default), and the status code to the `render()` function. 


**Template Context**

The Django Template Language substitutes variable data at the appropriately marked placeholders inside the HTML script. 

- use double curly brackets to mark a template variable. example:


```html
<html>
    <body>
        <h2>Hello, {{ name }}.</h2>
    </body>
</html>
```

The values to be substituted in all the template variables in the HTML script come from the Context object that we need to pass to the `render()` function. 

Django builds the `Context` object from a Python dictionary, with its keys corresponding to the template variable names. The template engine, during the processing of the template, fills the place of the variable with the corresponding value in the dictionary. 

- `render()` function call:

```python
render(request, template, context)
```

Since the context argument for the `render()` function is a dictionary, we can use the index to access a specific element. For example, if the context object is

```python
context = {"subjects": ["Phy", "Chem", "Maths"]}
```

then to render the 0th element in the template, we use `{{ subjects[0] }}`

If it is a dictionary as:

```python
context = {"subjects": {"Phy": 60, "Che":70, "Maths":80}}
```

the template variable to be used to display the marks of "Phy" subject should be `{{ subjects["Phy"] }}`. 

The dot (.) operator is used in the name of a template variable as a lookup for a certain attribute of an object. Example:

```python
context = { "teacher": Teacher(id = 1, name = "Anand Bose",
subject = "Data Science", qualification = "ME, Ph.D")}
```

- to show the name of the teacher in the template output, the name of the template variable should be `{{ teacher.name }}`.

**Template Tags**

Django Template Language provides various tags that add enhanced processing of the context, such as conditional formatting, iterating over a collection etc. 

- template tags are put inside the symbols `{% and %}`. 


**1. `{% if %}` Tag**

To incorporate conditional processing inside the template, DTL has `{% if %}`, `{% elif %}`, `{% else %}`, and `{% endif %}` tags.

- the `{% if %}` tag evaluates a variable, and if it's "true", the contents of the subsequent block are output. 
- NB: each `{% if %}` tag must have a closing `{% endif %}` tag. in between there may be one or more `{% elif %}` tags and `{% else %}` tag.

Now applying the same principle to our defined Book model. We are gonna add a new Boolean field `ebook` to indicate whether the book is available in ebook format or not.

```python
ebook = models.BooleanField(default=True)
```

- the default value of this field is True i.e., all books are available in ebook format.

**2. `{% for %}` Tag**

The `for` tag is employed in a template when the context variable is a collection of objects and we want to iterate over the collection.

- NB: every `{% for %}` must have a corresponding `{% endfor %}` tag.

Example: The view function below sends a list as the context to a given template.

```python
def langs(request):
    context = {"langs": ["Python", "Java", "C++"]}
    return render(request, 'template.html', context)
```

- here, we emplooy a `{% for %}`.. `. {% endfor %}` pair of tags to display the list of languages as the response. 

```html
<ul>
    {% for lang in langs %}
        <li>{{ lang }}</li>
</ul>
```

- Django outputs the list when the browser is pointed to the URL route list/ [should be mapped to the `langs()` view in the `urls.py` module].

## Form Templates

The view functions we defined previously are basically invoked when a user visits their corresponding URL routes with the `HTTP` `GET` request, which retrieves one or more resources from the server.

- `books()` view retrieves a list of books
- `book()` view retrieves a book whose ID matches with the ID parameter in parses from the URL. 

To add a new resource i.e., a book or to update any existing resource, we need to send a `POST` request, along with the data to add or upsate.

An HTML form collects the data from the user in appropriate input elements (such as text box, radio buttons, drop-downs, etc) and sends it to a function on the server that parses the request data and uses it to add/ update a book. 

NB: Django offers a robust form rendering API that makes it very convenient to construct a form with elements matching with the types of fields in the model definition and validate the data entered by the user before performing any action such as adding a new object or updating an existing object.

**HTML Form**

A simple HTML form that accepts input for fields in the Book model.

Some things to note:

- the method attribute of the form should be set to `POST`.
- when the form is submitted, the form data is sent to a view function `addbook()`, which is the action attribute of the form.

> NOTE: `{% csrf_token %}` tag inside the `<form>` ..  `</form>` code. This tag is Django’s mechanism against the CSRF attacks.