# IFZA Care — Hospital Management System

A website that keeps track of a hospital's **doctors**, **patients**, **appointments**, and **messages from visitors**.

This README is written for someone with **no programming background**. It explains what every piece of technology is, what every folder does, and how the whole thing fits together — in plain English, with analogies. If a word looks technical, it is explained the first time it appears, and again in the [Glossary](#17-glossary) at the bottom.

---

## Table of contents

1. [What is this thing, really?](#1-what-is-this-thing-really)
2. [Get it running in 5 minutes](#2-get-it-running-in-5-minutes)
3. [How any website works (the 30-second version)](#3-how-any-website-works-the-30-second-version)
4. [The technologies, one at a time](#4-the-technologies-one-at-a-time)
5. [How Django organises everything — the restaurant analogy](#5-how-django-organises-everything--the-restaurant-analogy)
6. [A guided tour of every file and folder](#6-a-guided-tour-of-every-file-and-folder)
7. [The database explained](#7-the-database-explained)
8. [Code concepts, explained simply](#8-code-concepts-explained-simply)
9. [Follow one real click, start to finish](#9-follow-one-real-click-start-to-finish)
10. [The four screens of data](#10-the-four-screens-of-data)
11. [How the app keeps itself safe](#11-how-the-app-keeps-itself-safe)
12. [The visual design](#12-the-visual-design)
13. [What changed from the original version](#13-what-changed-from-the-original-version)
14. [How to do common tasks](#14-how-to-do-common-tasks)
15. [Troubleshooting](#15-troubleshooting)
16. [Ideas for what to build next](#16-ideas-for-what-to-build-next)
17. [Glossary](#17-glossary)

---

## 1. What is this thing, really?

Imagine a hospital's front desk. All day long, somebody there has to:

- keep a **list of doctors** — who works here, what they specialise in, their phone number;
- keep a **list of patients** — name, age, blood group, address;
- **book appointments** — this patient, with that doctor, at 3pm on Tuesday;
- **answer messages** from people who write in asking questions.

Traditionally that is a paper register, or a very tired spreadsheet. Both have the same problems: two people can book the same doctor for the same minute, phone numbers get written down wrong, and finding one patient's record means flipping through pages.

**This project is that front desk, as a website.** It has two halves:

| Half | Who it's for | What's there |
|---|---|---|
| **The public site** | Anybody on the internet | Home page, list of doctors, an About page, and a contact form |
| **The dashboard** | Hospital staff only (password required) | Add/edit/delete doctors, patients and appointments; read messages |

Nothing about it is clever or futuristic. It just does those four everyday jobs carefully, and refuses to let you make the common mistakes.

> **Note:** "IFZA Care" is a made-up hospital. This is a learning project, not a real clinic, and it should not be used to store real patient information.

---

## 2. Get it running in 5 minutes

You need **Python** installed (version 3.10 or newer). Everything else is downloaded for you.

Open a terminal (**PowerShell** on Windows, **Terminal** on Mac/Linux) in the project folder, then run these commands **one line at a time**:

```powershell
# 1. Create a private, isolated box for this project's tools
python -m venv .venv

# 2. Step inside that box
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate         # Mac / Linux — use this line instead

# 3. Install the tools the project needs (just Django)
pip install -r requirements.txt

# 4. Build the empty database tables
python manage.py migrate

# 5. Fill it with realistic sample data so there's something to look at
python manage.py seed_demo

# 6. Create your staff login (it will ask for a username and password)
python manage.py createsuperuser

# 7. Start the website
python manage.py runserver
```

Now open your web browser and go to **http://127.0.0.1:8000/**

- The public site is the home page.
- Click **Staff Login** and sign in with the username and password you just created.

To stop the website, press `Ctrl + C` in the terminal.

**What just happened, in plain terms:** you made a private toolbox (step 1–2), put Django in it (step 3), created an empty filing cabinet (step 4), filled the filing cabinet with sample files (step 5), gave yourself a key to the staff area (step 6), and switched the lights on (step 7).

---

## 3. How any website works (the 30-second version)

Every website, without exception, works like ordering food at a counter:

1. **You (the browser)** ask for something: *"give me the page at /doctors/"*. This is called a **request**.
2. **The kitchen (the server)** — a program running on a computer somewhere — receives that request, does whatever work is needed, and hands back a finished page. This is called a **response**.
3. Your browser draws that page on your screen.

That's it. Everything else in this README is detail about **what happens inside the kitchen**.

Two more words you'll see everywhere:

- **URL** — the web address, like `http://127.0.0.1:8000/dashboard/doctors/`. It is just the name of what you're asking for.
- **`127.0.0.1` / `localhost`** — a special address meaning *"this very computer"*. When you run the project, the website only exists on your own machine. Nobody else on the internet can see it.

---

## 4. The technologies, one at a time

### Python

**What it is:** a programming language — a way of writing instructions a computer can follow.

**Why this one:** Python is famous for reading almost like English. Here is real code from this project:

```python
if not contact_msg.is_read:
    contact_msg.is_read = True
```

You can guess what it does without knowing Python: *"if this message hasn't been read, mark it as read."* That readability is the whole point.

Python files end in `.py`.

### Django

**What it is:** a **framework** for building websites in Python.

**What a framework means:** imagine building a house. You *could* mill your own timber and forge your own nails — or you could start with the foundations, walls and plumbing already in place and just decide where the rooms go. Django is the second option. It comes with the boring-but-essential parts already built: talking to a database, handling logins, protecting against common attacks, generating HTML pages.

**What Django gives this project for free:**

- A login system (usernames, passwords, "who is signed in right now")
- Protection against several classic web attacks
- A way to describe database tables in Python instead of writing database code
- A ready-made admin back office at `/django-admin/`
- The `manage.py` command tool you used in the quick start

We're using **Django 5.2**.

### pip and the virtual environment

- **pip** is Python's app store. `pip install django` downloads and installs Django.
- A **virtual environment** (the `.venv` folder) is a private toolbox *just for this project*.

**Why the toolbox matters:** suppose you have two projects — one needs Django version 3, the other needs version 5. If you installed both onto your computer directly, they'd fight. A virtual environment gives each project its own copy, so they never collide. `.venv` is disposable: delete it and rebuild it any time with the commands in step 1–3 above.

**`requirements.txt`** is the shopping list — it records exactly which tools this project needs, so anyone can recreate your toolbox with one command.

### SQLite (the database)

**What a database is:** a set of tables, exactly like spreadsheet tabs, that a program can search through instantly. This project has four tables: Doctors, Patients, Appointments, and Contact messages.

**What SQLite is:** the simplest kind of database — the entire thing is *one file* on your disk, called `db.sqlite3`. There is no separate database program to install or start up. Copy that file and you've copied the whole database; delete it and you've deleted everything.

Bigger hospitals would use PostgreSQL or MySQL, which run as separate programs and handle thousands of users at once. Django can switch to those by changing about four lines in `settings.py` — the rest of the code stays identical.

### HTML

**What it is:** the language that describes the *content and structure* of a web page. Not how it looks — just what's there.

```html
<h1>All patients</h1>
<p>12 patients registered.</p>
```

`<h1>` means "this is a big heading", `<p>` means "this is a paragraph". Those angle-bracket labels are called **tags**, and they almost always come in pairs: `<p>` opens, `</p>` closes.

### CSS

**What it is:** the language that describes how the HTML should *look* — colours, spacing, fonts, layout.

```css
.btn--primary {
  background: linear-gradient(140deg, #43a047, #2a712f);
  color: #ffffff;
  border-radius: 999px;
}
```

That says: anything labelled `btn--primary` gets a green gradient background, white text, and fully rounded corners.

**The key idea:** HTML and CSS are deliberately separate. HTML says *"there is a button here"*; CSS says *"buttons are green and rounded"*. Change the CSS once and every button on the site changes at the same time. All the styling for this entire project lives in a single file: `hospitals/static/css/theme.css`.

### JavaScript

**What it is:** the language that makes a page *do things* after it has loaded, without asking the server again.

In this project JavaScript is deliberately kept tiny — about 55 lines in `hospitals/static/js/app.js` — and handles only four small jobs:

1. Opening the menu when you tap the ☰ button on a phone
2. Sliding the dashboard sidebar in and out on small screens
3. Fading away the little green "Saved successfully" notifications after a few seconds
4. Asking *"are you sure?"* before you delete something

Everything important happens on the server, so the site still works correctly even if JavaScript fails.

---

## 5. How Django organises everything — the restaurant analogy

This is the single most important section. Django splits every page into four jobs. Picture a restaurant:

| Restaurant | Django | In this project | Where it lives |
|---|---|---|---|
| 🚪 **The host** who reads your booking and points you at the right table | **URLs** | "The address `/dashboard/doctors/` means: show the doctor list" | `hospitals/urls.py` |
| 👨‍🍳 **The chef** who does the actual work | **View** | "Fetch all doctors, filter by the search box, cut into pages of 10" | `hospitals/views.py` |
| 🗄️ **The pantry** where ingredients are stored | **Model** | "A Doctor has a name, a speciality, a phone number, a fee" | `hospitals/models.py` |
| 🍽️ **The plating** — arranging food so it looks good | **Template** | The actual HTML page the visitor sees | `hospitals/templates/` |

Django's official name for this is **MVT — Model, View, Template**.

The flow for every single page is always the same:

```
Browser asks for a URL
        │
        ▼
   urls.py  ─── "which view handles this address?"
        │
        ▼
   views.py ─── the chef starts work
        │
        ├──► models.py ──► database   "give me all the doctors"
        │                      │
        │◄─────────────────────┘      here they are
        │
        ▼
  templates/  ─── pour the data into an HTML page
        │
        ▼
Browser receives finished HTML and draws it
```

**Why bother splitting it up?** Because each piece can then change without disturbing the others. Want the doctor list to look completely different? Edit only the template. Want to add a "years of experience" field? Edit only the model. Want the page to live at a different web address? Edit only `urls.py`. In the original version of this project these jobs were tangled together, which is exactly why it had bugs.

---

## 6. A guided tour of every file and folder

```
Hospital-Management-System-DB/
│
├── manage.py                  ← the project's remote control
├── requirements.txt           ← the shopping list of tools needed
├── db.sqlite3                 ← the entire database, in one file (created by you)
├── .venv/                     ← your private toolbox (created by you)
│
├── HospitalManagementSystem/  ← PROJECT-WIDE SETTINGS
│   ├── settings.py            ← the control panel
│   ├── urls.py                ← the top-level address book
│   ├── wsgi.py / asgi.py      ← plumbing for real web hosting
│   └── __init__.py
│
├── hospitals/                 ← THE APP: all the actual hospital features
│   ├── models.py              ← what a Doctor / Patient / Appointment IS
│   ├── views.py               ← what happens on each page
│   ├── forms.py               ← checking what people type before saving it
│   ├── urls.py                ← the app's address book
│   ├── admin.py               ← settings for Django's built-in back office
│   ├── context_processors.py  ← data that appears on every single page
│   │
│   ├── migrations/            ← the database's change history
│   ├── management/commands/   ← custom manage.py commands (seed_demo)
│   │
│   ├── templates/             ← THE HTML PAGES
│   │   ├── base_public.html   ← shell for visitor pages (header + footer)
│   │   ├── base_admin.html    ← shell for staff pages (green sidebar)
│   │   ├── partials/          ← small reusable chunks
│   │   └── ... 14 more pages
│   │
│   └── static/                ← FILES SENT TO THE BROWSER UNCHANGED
│       ├── css/theme.css      ← all the styling for the whole site
│       ├── js/app.js          ← the small amount of JavaScript
│       └── images/            ← leftover images from the old version (unused)
│
└── _legacy_ui/                ← the OLD templates, kept as a backup
```

### The important files, explained

**`manage.py`** — the remote control. You never edit it; you just run commands through it:

| Command | What it does |
|---|---|
| `python manage.py runserver` | Switch the website on |
| `python manage.py migrate` | Apply database changes |
| `python manage.py makemigrations` | Write down a database change you made |
| `python manage.py createsuperuser` | Create a staff login |
| `python manage.py seed_demo` | Fill the database with sample data |

**`settings.py`** — the control panel. Which features are switched on, where the database file lives, what timezone to use, and the **secret key** (a long random string Django uses to sign things — like the hospital's official stamp; anyone who has it could forge messages, which is why real deployments keep it out of the code).

**Project vs. App:** the `HospitalManagementSystem/` folder is the **project** (settings that apply to everything). The `hospitals/` folder is an **app** (one self-contained feature area). A big site might have several apps — `hospitals`, `billing`, `pharmacy` — each in its own folder. This project has one.

---

## 7. The database explained

### What "a model" means

A **model** is a Python description of one table. Here is the real Doctor model, with every line explained:

```python
class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20, validators=[phone_validator])
    email = models.EmailField(blank=True)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_available = models.BooleanField(default=True)
```

- `class Doctor(models.Model)` — "I am defining a thing called Doctor, and it is a database table."
- `name = models.CharField(max_length=100)` — "Doctors have a name. It is text, at most 100 characters."
- `models.EmailField(blank=True)` — "an email address; `blank=True` means it is optional."
- `models.DecimalField(...)` — "a number with decimal places, for money."
- `models.BooleanField(default=True)` — "a yes/no switch, which starts as yes."
- `validators=[phone_validator]` — "before saving, run this check" (explained below).

Django turns that into a real database table with matching columns. **You never write database code yourself.**

### Field types you'll see in this project

| Field type | Holds | Example |
|---|---|---|
| `CharField` | Short text | `"Anita Sharma"` |
| `TextField` | Long text | A whole enquiry message |
| `EmailField` | Text that must look like an email | `"a@b.com"` |
| `IntegerField` / `PositiveIntegerField` | Whole numbers | `34` (age) |
| `DecimalField` | Numbers with decimals — used for money | `900.00` |
| `BooleanField` | Yes/no | `True` |
| `DateField` / `TimeField` | A date / a time | `2026-08-19` / `14:30` |
| `ForeignKey` | A link to another table | This appointment's doctor |

### The four tables in this project

**Doctor** — name, speciality, mobile, email, consultation fee, available yes/no.

**Patient** — name, gender, age, blood group, mobile, email, address.

**Appointment** — which doctor, which patient, date, time, reason, and a **status** that is one of *Scheduled*, *Completed* or *Cancelled*.

**Contact** — a message from the public contact form: name, phone, email, subject, message, date, and read yes/no.

### ForeignKey — how tables link together

An appointment isn't much use on its own; it has to point at a doctor and a patient. That's a **ForeignKey**:

```python
doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
```

Think of it as a **cross-reference**. The appointment doesn't copy the doctor's name into itself — it stores a pointer saying *"doctor number 3"*. That matters: if Dr. Sharma changes her phone number, you update it in one place and every appointment automatically shows the new number.

Two extra bits:

- **`on_delete=models.CASCADE`** — "if this doctor is deleted, delete their appointments too." *Cascade* as in a waterfall: the deletion flows downstream. The alternative would be leaving appointments pointing at a doctor who no longer exists.
- **`related_name='appointments'`** — lets you go *backwards* along the link. Because of this, `doctor.appointments.count()` works and gives you how many appointments that doctor has.

### Migrations — the database's change history

Here's a problem: your database already exists and has data in it. Now you want to add a "blood group" column. You can't just start using it — the table doesn't have that column yet.

**A migration is a written instruction for changing the database's shape.** They are numbered files in `hospitals/migrations/`, and each one records one set of changes:

```
0001_initial.py             ← create the first three tables
0002_contact.py             ← add the Contact table
0005_modernise_schema.py    ← this rewrite's changes
```

The workflow:

1. You edit `models.py` (say, add a field).
2. `python manage.py makemigrations` — Django compares your models to the last known state and writes a new numbered file describing the difference.
3. `python manage.py migrate` — Django reads any files not yet applied and actually changes the database.

**Why this is worth the trouble:** it's version control for your data's shape. Every developer's database ends up identical, in the right order, and nobody has to remember "oh, and you need to add a column by hand."

Migration `0005` in this project was **written by hand** rather than generated, because it needed to do something clever: carry the old data across as the shape changed. For example, the old code stored "has this message been read?" as the *text* `"yes"` or `"no"`. The new code uses a proper true/false column. The migration adds the new column, copies `"yes"` → `true` for every existing row, and only then removes the old column — so nothing is lost.

### The ORM — talking to the database in Python

**ORM** stands for Object-Relational Mapper. It means: **you write Python, Django writes the database code.**

Databases normally speak a language called SQL:

```sql
SELECT * FROM hospitals_doctor WHERE specialization LIKE '%Cardio%' ORDER BY name;
```

With Django you write this instead:

```python
Doctor.objects.filter(specialization__icontains="Cardio").order_by("name")
```

Both do exactly the same thing. The Python version is easier to read, and — importantly — safe by default from a classic attack called SQL injection (see [section 11](#11-how-the-app-keeps-itself-safe)).

Common patterns you'll find in `views.py`:

| Code | Means |
|---|---|
| `Doctor.objects.all()` | Every doctor |
| `Doctor.objects.count()` | How many doctors |
| `Doctor.objects.filter(is_available=True)` | Only available doctors |
| `Doctor.objects.get(id=3)` | The one doctor with ID 3 |
| `Doctor.objects.create(name="...")` | Add a new doctor |
| `.order_by('name')` | Sort alphabetically |
| `.exclude(status='Cancelled')` | Everything except cancelled |

Those double underscores are Django's way of adding a condition:

- `name__icontains="ani"` — name **contains** "ani", **i**gnoring capital letters
- `date__gte=today` — date is **g**reater **t**han **o**r **e**qual to today
- `doctor__name="Anita"` — follow the link to the doctor, then check *their* name

---

## 8. Code concepts, explained simply

### Views

A **view** is a Python function that answers one kind of page request. Every view takes a `request` and returns a response. Here is a complete one from this project:

```python
@staff_required
def view_doctor(request):
    query = request.GET.get('q', '').strip()
    doctors = Doctor.objects.annotate(total_appointments=Count('appointments')).order_by('name')
    if query:
        doctors = doctors.filter(Q(name__icontains=query) | Q(specialization__icontains=query))
    return render(request, 'view_doctor.html', {'page': paginate(request, doctors), 'query': query})
```

Line by line:

1. `@staff_required` — a **decorator** (explained below): only signed-in staff may run this.
2. `query = request.GET.get('q', '')` — read whatever the user typed in the search box. If they typed nothing, use an empty string.
3. `Doctor.objects.annotate(...)` — fetch all doctors, and for each one also count their appointments.
4. `if query:` — only if they actually searched, narrow the list. `Q(...) | Q(...)` means **or**: match the name *or* the speciality.
5. `return render(...)` — take the template `view_doctor.html`, pour in the data, and send back the finished page.

### Decorators

A **decorator** is a line starting with `@` written directly above a function. It wraps that function in extra behaviour without changing the function itself.

Think of it as a **bouncer standing at a door**. The room (the function) doesn't know or care about the bouncer; the bouncer just checks everyone before they get in.

```python
@staff_required          # bouncer #1: are you signed-in staff?
@require_POST            # bouncer #2: did you arrive by form submission, not a link?
def Delete_Doctor(request, pid):
    ...
```

Both bouncers must be satisfied before the delete code runs. Writing that check once as a decorator and reusing it on 15 views is far safer than copy-pasting the same `if` statement 15 times and forgetting it on one of them — which is exactly the bug the original version had.

### Templates

A **template** is an HTML page with blanks that get filled in. The special `{{ }}` and `{% %}` markers are instructions to Django, and they never reach the browser.

```html
<h2>All patients</h2>
<p>{{ page.paginator.count }} patients registered.</p>

{% for patient in page.object_list %}
  <tr>
    <td>{{ patient.name }}</td>
    <td>{{ patient.age|default:"—" }}</td>
  </tr>
{% endfor %}
```

- `{{ patient.name }}` — **print a value here**.
- `{% for ... %} ... {% endfor %}` — **repeat this chunk** once per patient.
- `{% if ... %} ... {% endif %}` — **only include this** if something is true.
- `|default:"—"` — a **filter**. Filters transform a value on its way out: `|default:"—"` shows a dash if the value is empty, `|date:"d M Y"` formats a date nicely, `|upper` capitalises.

### Template inheritance — write the header once

Every page needs the same header, footer, and styling. Copying that into 16 files means fixing 16 files whenever the phone number changes.

Instead, `base_public.html` defines the shell with labelled holes:

```html
<header>...the site header, written once...</header>
<main>{% block body %}{% endblock %}</main>     ← the hole
<footer>...the site footer, written once...</footer>
```

And each real page fills the hole:

```html
{% extends 'base_public.html' %}
{% block body %}
  <h1>Contact the hospital</h1>
{% endblock %}
```

There are two shells in this project: `base_public.html` (visitor pages, header on top) and `base_admin.html` (staff pages, green sidebar on the left).

**Partials** (`templates/partials/`) are the same idea for small pieces. `partials/field.html` draws one form input with its label and error message; every form on the site includes it, so every input on the site looks and behaves identically.

### Forms and validation

**Validation** means checking that what somebody typed makes sense *before* saving it.

The original version of this project did no checking at all. This version uses Django **forms**, which are objects that know what fields exist and what counts as valid:

```python
class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name', 'specialization', 'mobile', 'email', 'consultation_fee', 'is_available']
```

`ModelForm` means *"build the form automatically from the Doctor model"* — Django already knows the field names and types, so we don't repeat them.

The view then does:

```python
if request.method == 'POST' and form.is_valid():
    form.save()
```

`form.is_valid()` runs every check. If anything fails, the page is redisplayed with red error messages beside the offending fields and **nothing is saved**.

Three kinds of check happen:

1. **Automatic** — an `EmailField` must contain an email; a required field can't be blank.
2. **Validators** — reusable rules attached to a field:
   ```python
   phone_validator = RegexValidator(
       regex=r'^\+?[0-9][0-9\s\-]{6,18}$',
       message="Enter a valid phone number, for example +91 98765 43210.",
   )
   ```
   That pattern says: optionally a `+`, then a digit, then 6–18 more digits/spaces/dashes.
3. **Custom rules** — your own logic. This one prevents double-booking:
   ```python
   def clean(self):
       ...
       if clash.exists():
           raise forms.ValidationError(
               f"Dr. {doctor.name} already has an appointment at that date and time."
           )
   ```

### GET and POST — the two ways a browser asks for things

This distinction matters more than it sounds.

| | **GET** | **POST** |
|---|---|---|
| Used for | *Reading* — show me a page | *Changing* — save, update, delete |
| Triggered by | Clicking a link, typing an address | Submitting a form |
| Data goes | In the URL (`?q=cardio`) | Hidden in the request body |
| Safe to repeat? | Yes | No — could save twice |

**The golden rule: a GET must never change anything.**

The original version broke this rule badly. Deleting a doctor was an ordinary link:

```html
<a href="/delete_doctor/3">Delete</a>
```

That looks harmless but is genuinely dangerous, because things follow links automatically without a human clicking: browsers pre-load links to make them feel faster, search engines crawl them, some antivirus and email scanners visit every link they see. Any one of those could silently delete records.

In this version, every delete is a form that POSTs, protected by a decorator that rejects anything else:

```html
<form method="post" action="{% url 'delete_doctor' doctor.id %}" data-confirm="Delete Dr. Sharma?">
  {% csrf_token %}
  <button type="submit">Delete</button>
</form>
```

### URL routing and named URLs

`hospitals/urls.py` is the address book:

```python
path('dashboard/doctors/<int:pid>/edit/', views.edit_doctor, name='edit_doctor'),
```

- `'dashboard/doctors/<int:pid>/edit/'` — the address pattern. `<int:pid>` means *"a whole number goes here; call it `pid`"*. So `/dashboard/doctors/7/edit/` runs `edit_doctor(request, pid=7)`.
- `name='edit_doctor'` — a **nickname** for this address.

That nickname is the important part. In templates you never write the address by hand:

```html
<a href="{% url 'edit_doctor' doctor.id %}">Edit</a>
```

Django looks up the nickname and builds the correct address. So if you later decide the page should live at `/staff/physicians/7/modify/`, you change **one line** in `urls.py` and every link across the whole site follows automatically. Hard-coded addresses would mean hunting through every file.

### Context and context processors

**Context** is the bag of data a view hands to a template:

```python
return render(request, 'view_doctor.html', {'page': ..., 'query': query})
```

That dictionary *is* the context. The template can then use `{{ query }}` and `{{ page }}`.

But some things are needed on *every* page — like the little unread-message badge in the sidebar. Passing it from all fifteen views would be tedious and easy to forget. A **context processor** is a function that quietly adds something to every template's context:

```python
def sidebar_badges(request):
    if user.is_authenticated and user.is_staff:
        return {'unread_message_count': Contact.objects.filter(is_read=False).count()}
    return {}
```

Registered once in `settings.py`, and now `{{ unread_message_count }}` works everywhere.

### Pagination

Showing 5,000 patients on one page would be slow and unusable. **Pagination** cuts a long list into pages:

```python
def paginate(request, queryset):
    return Paginator(queryset, PAGE_SIZE).get_page(request.GET.get('page'))
```

`Paginator(queryset, 10)` means "ten rows per page", and `get_page` fetches whichever page the visitor asked for via `?page=3`.

One subtlety worth knowing: **a paginated list must have a guaranteed sort order.** Without one the database may return rows in any order it likes, and the same patient could appear on both page 1 and page 2 while another vanishes entirely. That is why the views end with `.order_by('name')`.

### Static files

**Static files** are files sent to the browser exactly as they are, with no processing: CSS, JavaScript, images, fonts. They live in `hospitals/static/`.

Templates never hard-code the path. They do this:

```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/theme.css' %}">
```

`{% static %}` works out the correct address. On a real live website the files usually move to a fast delivery network with cache-busting names like `theme.a3f9c2.css`; using `{% static %}` means that switch requires no template changes.

---

## 9. Follow one real click, start to finish

Let's trace exactly what happens when a staff member books an appointment. This ties every concept together.

**Step 1 — The staff member clicks "Book appointment".**
The browser sends a **GET** request for `/dashboard/appointments/add/`.

**Step 2 — `urls.py` matches the address.**
```python
path('dashboard/appointments/add/', views.add_appointment, name='add_appointment'),
```
Django calls `add_appointment(request)`.

**Step 3 — The bouncer checks the door.**
`@staff_required` asks: is this person signed in, and are they staff? If not, they're redirected to the login page and nothing else runs.

**Step 4 — The view builds an empty form.**
```python
form = AppointmentForm(request.POST or None)
```
It's a GET, so `request.POST` is empty and the form starts blank. While building itself the form asks the database for the list of doctors — but only the available ones:
```python
available = Doctor.objects.filter(is_available=True)
```
That's why Dr. Vikram Rao, who is marked off duty, doesn't appear in the dropdown.

**Step 5 — The template renders.**
`appointment_form.html` extends `base_admin.html` (so it gets the green sidebar for free) and includes `partials/field.html` six times, once per field. The finished HTML goes back to the browser.

**Step 6 — The staff member fills it in and clicks Book.**
The browser sends a **POST** request to the same address, carrying the typed values plus a hidden CSRF token.

**Step 7 — The same view runs again, but differently.**
This time `request.POST` has data, so the form is filled in and `form.is_valid()` runs every check:

- Is a doctor chosen? A patient? A date? A time?
- Is the date in the past? → *"An appointment cannot be booked in the past."*
- Does this doctor already have a live appointment at that exact date and time?
  ```python
  clash = Appointment.objects.filter(doctor=doctor, date=date, time=time).exclude(status='Cancelled')
  ```
  If so → *"Dr. Sharma already has an appointment at that date and time."*

**Step 8a — If anything failed:** the same page comes back with red messages beside the problem fields, everything else still filled in, and **nothing saved**.

**Step 8b — If everything passed:**
```python
appointment = form.save()
messages.success(request, f"Appointment booked for {appointment.patient.name}...")
return redirect('view_appointment')
```
The row is written to the database, a success note is queued, and the browser is sent to the appointments list.

**Step 9 — The list page loads and shows the green toast.**
`partials/toasts.html` finds the queued message and displays it; `app.js` fades it away after six seconds.

**Step 10 — The last line of defence.**
Even if two staff members clicked Book at the same instant and both passed the check in step 7, the *database itself* refuses the second one:

```python
models.UniqueConstraint(
    fields=['doctor', 'date', 'time'],
    condition=~models.Q(status='Cancelled'),
    name='unique_active_doctor_slot',
)
```

That's a **constraint** — a rule enforced by the database, not the code. The form check gives a friendly message; the constraint guarantees correctness no matter what. (`~` means "not", so cancelled appointments are excluded and free up their slot.)

---

## 10. The four screens of data

### Doctors
Add, edit, delete, and search doctors by name, speciality or phone. Each doctor has a consultation fee and an **Is available** switch — untick it and they disappear from new booking dropdowns without deleting any history.

### Patients
Register, edit, delete and search patients. Search covers name, phone, address and blood group. Each row shows how many appointments that patient has had.

### Appointments
Book, edit and delete appointments. Filter by status, or search by doctor, patient or reason. Each scheduled appointment has quick buttons:

- **Done** → marks it Completed
- **✕** → marks it Cancelled (which frees the time slot for someone else)

### Enquiries
Messages sent through the public contact form arrive in **Unread**. Opening one moves it to **Read** automatically. You can move it back to unread, delete it, or click "Reply by email" to open your mail program. The sidebar shows a live count of unread messages.

---

## 11. How the app keeps itself safe

Web security sounds intimidating but the ideas are simple. Django handles most of it; here is what's actually protecting this site.

### CSRF protection

**The attack:** you are signed in to the hospital dashboard in one browser tab. In another tab you open a webpage a stranger sent you. That page secretly contains a hidden form that submits to `yourhospital.com/dashboard/doctors/7/delete/`. Because you're signed in, your browser helpfully attaches your login cookie — and the doctor is deleted. You never clicked anything.

This is **Cross-Site Request Forgery**: a different site *forging* a request as you.

**The defence:** every form on this site contains one line:

```html
{% csrf_token %}
```

That inserts a hidden random value that Django also stored in your session. When the form comes back, Django checks the two match. The attacker's page can't read that value — browsers forbid one site from reading another site's data — so their forged request is rejected. **Every form in this project has this line.**

### Passwords are never stored

Django never keeps your actual password. It stores a **hash** — the result of scrambling the password through a one-way mathematical function. `hunter2` might become `pbkdf2_sha256$870000$k9Xz...`.

**One-way** is the key word: you cannot work backwards from the scrambled version. When you log in, Django scrambles what you typed and compares the two scrambles. Even someone who steals the whole database cannot read anyone's password.

### Authentication vs. authorisation

Two words that sound alike but mean different things:

- **Authentication** — *who are you?* (checking your username and password)
- **Authorisation** — *what are you allowed to do?* (are you staff?)

This project needs both. `user.is_authenticated` means "signed in as somebody". `user.is_staff` means "allowed into the dashboard".

**This distinction was a real security bug in the original version.** Several pages — editing doctors, editing patients, and all the message pages — only checked `is_authenticated`. That means *any* registered account, including a non-staff one, could edit medical records. Every protected page in this version checks `is_staff`.

### Sessions and cookies

**A cookie** is a small piece of text your browser stores for a site and sends back on every visit. **A session** is how Django remembers you're logged in: it puts a meaningless random ID in a cookie, and keeps the real information ("this is user #4") on the server. So even if someone reads the cookie, it tells them nothing.

### SQL injection

**The attack:** if code builds a database query by gluing text together, someone can type database commands into a search box and have them executed.

**The defence:** the ORM. Because you write `Doctor.objects.filter(name__icontains=query)` instead of assembling text, Django always keeps the user's input separate from the command. This attack is essentially impossible here.

### Escaping (Cross-Site Scripting)

**The attack:** someone types `<script>steal_everything()</script>` into the contact form. If the dashboard displayed that raw, the browser would *run* it when staff opened the message.

**The defence:** Django templates automatically **escape** everything they print, turning `<` into `&lt;` so it displays as harmless text instead of running. This is on by default and requires no effort — but it's the reason you should be very cautious about ever switching it off.

### DEBUG mode

`settings.py` has `DEBUG = True`. In debug mode, errors show a detailed page with your code and settings — brilliant while building, **dangerous in public**, because it reveals how your site works.

In this version it reads from an environment variable so a real deployment can switch it off without editing code:

```python
DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() in ('1', 'true', 'yes')
```

---

## 12. The visual design

The whole look is **grass green and white**, defined in one file: `hospitals/static/css/theme.css`. There is no Bootstrap, no jQuery, no icon font, and nothing downloaded from the internet at page load — the site works fully offline.

### Colour

Rather than scattering colour codes through the file, the palette is declared once at the top as **CSS custom properties** (variables):

```css
:root {
  --green-500: #43a047;   /* the main grass green */
  --green-700: #2a712f;   /* darker, for gradients and hovers */
  --green-900: #163b19;   /* almost-black green, for the footer */
  --green-50:  #f3faf4;   /* barely-there green, the page background */
}
```

Everything else refers to those names — `background: var(--green-500)`. **Changing the whole site's colour scheme means editing four lines.** Try it: change `--green-500` to a blue and reload.

The greys are deliberately mixed with a trace of green so nothing looks cold beside the greens.

### Layout

- **Public pages** — sticky white header, a hero with a live-stats card and an animated pulse line, then cards on a soft green background, and a deep green footer.
- **Staff pages** — a fixed dark-green sidebar on the left, a sticky white top bar, content on a very pale green background. Below 860px wide the sidebar slides away behind a ☰ button.

### Icons

All icons are **inline SVG** — drawn with maths rather than loaded as pictures. They're defined once in `templates/partials/icons.html` and used like this:

```html
<svg class="icon"><use href="#i-stethoscope"></use></svg>
```

Because they inherit the surrounding text colour and scale with font size, they always match. And since they're part of the page, there's no icon font to download and no flash of missing icons.

### Accessibility and responsiveness

- Every form input has a real `<label>` tied to it, so screen readers announce it correctly.
- Focus outlines are visible for keyboard users.
- Colour is never the only signal — status badges have text as well as colour.
- Wide tables scroll sideways inside their own box instead of breaking the page.
- Anyone who has "reduce motion" switched on in their operating system gets no animations.
- A print stylesheet hides the sidebar and buttons so printed pages contain just the data.

---

## 13. What changed from the original version

### Bugs that were fixed

| # | The problem | What it caused |
|---|---|---|
| 1 | Delete redirected to `'view_doctor.html'` — a template name, not a web address | Deleting a doctor, patient or appointment worked, then showed a **404 error page** |
| 2 | The dashboard redirected logged-out users to `'login_admin'`, a name that didn't exist | A **crash** for anyone visiting the dashboard while signed out |
| 3 | `Appointment.__str__` used `self.doctorname` (a typo for `self.doctor.name`) | **Crash** whenever an appointment was shown as text |
| 4 | `Contact.__str__` returned a number instead of text | **Crash** in the admin back office |
| 5 | Edit-doctor, edit-patient and all message pages checked only `is_authenticated`, not `is_staff` | **Any registered account could edit medical records** |
| 6 | Phone numbers stored as `IntegerField` | Leading zeros silently dropped; `+91` impossible to save |
| 7 | Deletes happened on GET links | Link-prefetchers and crawlers could **silently delete records** |
| 8 | Appointments matched doctors and patients by **name**, not ID | Two people with the same name = booking against the wrong record |
| 9 | `try/except:` with no error type, everywhere | Every failure showed the same useless "Something went wrong" |
| 10 | No validation anywhere | Any nonsense could be saved; nothing stopped double-booking |
| 11 | Django 3.2 settings incompatible with Python 3.14 | Project **would not start** on a current Python |

### What was added

**Data & rules**
- Appointment **status** — Scheduled / Completed / Cancelled, with one-click actions
- **Double-booking prevention**, enforced both in the form and by a database constraint
- **Past-date rejection** when booking
- Doctors gained email, consultation fee, and an availability switch
- Patients gained age, blood group and email
- Appointments gained a reason field

**Screens**
- Rebuilt dashboard: today's schedule, what's coming up, busiest doctors, recent registrations, live unread count
- **Search** on doctors, patients and appointments; **status filter** on appointments
- **Pagination** on every list
- A public **doctor directory** with its own search
- Read/unread trays for enquiries, with mark-unread and delete

**Under the hood**
- A `forms.py` layer that validates everything before saving
- A `staff_required` decorator replacing fifteen copy-pasted permission checks
- Green toast notifications instead of JavaScript `alert()` pop-ups
- `python manage.py seed_demo` to fill the database with realistic sample data
- `requirements.txt`, and secrets read from environment variables

**The interface** — rebuilt from nothing. No Bootstrap, no jQuery, nothing loaded from the internet. One stylesheet (~780 lines), one script (~55 lines), one icon sprite.

### Files kept as a backup

The old templates were **moved, not deleted**, to `_legacy_ui/templates/`. They are no longer used. Delete that folder whenever you're satisfied with the new interface.

Also unused now:
- `hospitals/static/vendor/` — old copies of Bootstrap and jQuery
- `hospitals/static/css/style.css`, `simple-sidebar.css`, `static/style.css` — old stylesheets
- `hospitals/static/images/` — the old photos are **watermarked stock images**, which is why the new design uses drawn graphics instead

None of these are referenced any more, and all can be deleted safely.

### Credit

The original version of this project appears to be the work of **Pankaj Panjwani**. The hospital branding in the new interface is generic placeholder text — replace "IFZA Care" and the contact details in `base_public.html` with whatever you like.

---

## 14. How to do common tasks

### Add a new field (e.g. "years of experience" for doctors)

1. Add the line to `hospitals/models.py`:
   ```python
   years_experience = models.PositiveIntegerField(default=0)
   ```
2. Add `'years_experience'` to the `fields` list in `DoctorForm` in `forms.py`.
3. Add it to the form template: `{% include 'partials/field.html' with field=form.years_experience %}`
4. Show it in `view_doctor.html` by adding a `<th>` and a `<td>`.
5. Run:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

### Change the colour scheme
Edit the `--green-*` variables at the top of `hospitals/static/css/theme.css` and refresh. If the browser seems to ignore you, hard-refresh with `Ctrl + Shift + R`.

### Change the hospital's name or contact details
`hospitals/templates/base_public.html` (header and footer) and `base_admin.html` (sidebar).

### Start over with a clean database
```powershell
# Delete db.sqlite3, then:
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
```

### Reset the sample data without touching your login
```powershell
python manage.py seed_demo --fresh
```

### Show more rows per page
Change `PAGE_SIZE = 10` at the top of `hospitals/views.py`.

---

## 15. Troubleshooting

**`'python' is not recognised`**
Python isn't installed, or isn't on your PATH. Reinstall from python.org and tick *"Add Python to PATH"*.

**`ModuleNotFoundError: No module named 'django'`**
Your virtual environment isn't active. Run `.\.venv\Scripts\Activate.ps1` — you should see `(.venv)` at the start of your prompt.

**`cannot be loaded because running scripts is disabled` (Windows)**
PowerShell is blocking the activate script. Run once:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**`no such table: hospitals_doctor`**
You skipped `python manage.py migrate`.

**`That port is already in use`**
Another copy is still running. Use a different port: `python manage.py runserver 8001`

**Login says "This account does not have admin access"**
The account exists but isn't staff. `createsuperuser` makes staff accounts; `create_user` does not.

**My CSS changes aren't showing**
Hard-refresh: `Ctrl + Shift + R` (Windows) or `Cmd + Shift + R` (Mac).

**"You have unapplied migrations"**
Run `python manage.py migrate`.

---

## 16. Ideas for what to build next

Roughly in order of difficulty:

1. **A "notes" field on appointments** for what the doctor recorded during the visit.
2. **Doctor working hours**, so the booking form only offers times that doctor actually works.
3. **A printable appointment slip** — a print-friendly page for the patient. (The print stylesheet already exists.)
4. **Email confirmations** on booking, using Django's built-in mail sending.
5. **Patient history page** — one page showing everything about one patient.
6. **Automated tests** — code that checks the code. Django has a test framework built in; the checks in section 9 are exactly the kind of thing worth writing as tests.
7. **Let patients request appointments themselves** from the public site, landing in a "pending" queue for staff to approve.
8. **Charts** on the dashboard — appointments per week, most common reasons.

---

## 17. Glossary

| Term | Plain-English meaning |
|---|---|
| **App** | One self-contained feature area of a Django project. This one is called `hospitals`. |
| **Authentication** | Checking *who you are* (username + password). |
| **Authorisation** | Checking *what you're allowed to do* (are you staff?). |
| **Backend** | The half that runs on the server, out of sight. |
| **Constraint** | A rule the database itself enforces, no matter what the code does. |
| **Context** | The bag of data a view hands to a template. |
| **Context processor** | A function that adds data to *every* template automatically. |
| **Cookie** | A small piece of text your browser stores for a site and sends back each visit. |
| **CRUD** | Create, Read, Update, Delete — the four things you do to records. |
| **CSRF** | An attack where another site forges a request as you. Blocked by `{% csrf_token %}`. |
| **CSS** | The language that controls how a page looks. |
| **Database** | Organised storage the computer can search instantly. Like spreadsheet tabs. |
| **Decorator** | An `@line` above a function that wraps it in extra behaviour, like a bouncer at a door. |
| **DEBUG mode** | A development setting that shows detailed errors. Must be off in public. |
| **Escaping** | Converting typed characters so they display as text instead of running as code. |
| **Field** | One column in a database table — one piece of information about a thing. |
| **ForeignKey** | A link from a row in one table to a row in another. |
| **Form** | The layer that checks what somebody typed before it's saved. |
| **Framework** | A pre-built foundation for software. Django is a web framework. |
| **Frontend** | The half that runs in your browser — HTML, CSS, JavaScript. |
| **GET** | A request that only reads. Must never change anything. |
| **Hash** | A one-way scramble. Used so passwords are never stored readably. |
| **HTML** | The language that describes what's on a page. |
| **JavaScript** | The language that makes pages interactive after loading. |
| **Migration** | A written instruction for changing the database's shape. |
| **Model** | A Python description of one database table. |
| **MVT** | Model–View–Template. Django's way of splitting up each page. |
| **ORM** | Object-Relational Mapper — write Python, Django writes the database code. |
| **Pagination** | Cutting a long list into numbered pages. |
| **pip** | Python's tool for installing packages. |
| **POST** | A request that changes something. Used by forms. |
| **Python** | The programming language this project is written in. |
| **QuerySet** | Django's word for "a list of database rows I'm about to fetch". |
| **Redirect** | Telling the browser "go to this other page instead". |
| **Request / Response** | The browser's question and the server's answer. |
| **Secret key** | A long random string Django uses to sign things. Must be kept private. |
| **Session** | How the server remembers you're logged in between pages. |
| **SQL** | The language databases speak. The ORM writes it for you. |
| **SQLite** | A whole database kept in one file. |
| **Static files** | CSS, JavaScript and images, sent to the browser unchanged. |
| **SVG** | An image described by maths, so it stays sharp at any size. |
| **Template** | An HTML page with blanks Django fills in. |
| **Template inheritance** | Writing the shared header/footer once and filling holes per page. |
| **URL** | A web address. |
| **Validation** | Checking that typed data makes sense before saving it. |
| **View** | The Python function that answers one kind of page request. |
| **Virtual environment** | A private toolbox of packages for one project. |

---

## Quick reference

```powershell
# Every time you sit down to work:
.\.venv\Scripts\Activate.ps1
python manage.py runserver

# After changing models.py:
python manage.py makemigrations
python manage.py migrate

# Useful:
python manage.py createsuperuser     # new staff login
python manage.py seed_demo --fresh   # reset the sample data
python manage.py check               # look for problems without starting
```

| Address | What's there |
|---|---|
| `/` | Public home page |
| `/doctors/` | Public doctor directory |
| `/about/` · `/contact/` | About page · contact form |
| `/login/` | Staff sign-in |
| `/dashboard/` | Staff dashboard |
| `/dashboard/doctors/` · `/patients/` · `/appointments/` | The three record lists |
| `/dashboard/messages/unread/` | Enquiry inbox |
| `/django-admin/` | Django's built-in back office |

**Built with:** Python 3 · Django 5.2 · SQLite · hand-written HTML, CSS and JavaScript.
