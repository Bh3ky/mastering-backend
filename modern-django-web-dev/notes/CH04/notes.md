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
