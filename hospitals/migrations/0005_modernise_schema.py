"""
Reshapes the four tables to match the rewritten models.

Written by hand (rather than generated) so that any data already sitting in an
existing db.sqlite3 is carried across instead of being thrown away:
  * `special` -> `specialization`, `date1` -> `date`, `time1` -> `time` are
    renames, so the values move with the column.
  * `isread` ("yes"/"no" text) is copied into the new true/false `is_read`
    column before the old one is dropped.
  * Columns that used to allow empty values are filled in first, because the
    new versions forbid empty.
"""

import django.core.validators
import django.db.models.deletion
import django.utils.timezone
from django.db import migrations, models

import hospitals.models


def fill_missing_values(apps, schema_editor):
    """Replace NULLs with sensible placeholders so the NOT NULL rules can apply."""
    Patient = apps.get_model('hospitals', 'Patient')
    Contact = apps.get_model('hospitals', 'Contact')

    Patient.objects.filter(mobile__isnull=True).update(mobile=0)
    Contact.objects.filter(name__isnull=True).update(name='Unknown')
    Contact.objects.filter(contact__isnull=True).update(contact='')
    Contact.objects.filter(email__isnull=True).update(email='')
    Contact.objects.filter(subject__isnull=True).update(subject='(no subject)')
    Contact.objects.filter(message__isnull=True).update(message='')
    Contact.objects.filter(msgdate__isnull=True).update(msgdate=django.utils.timezone.localdate())


def copy_isread_to_boolean(apps, schema_editor):
    Contact = apps.get_model('hospitals', 'Contact')
    Contact.objects.filter(isread__iexact='yes').update(is_read=True)


def copy_boolean_to_isread(apps, schema_editor):
    Contact = apps.get_model('hospitals', 'Contact')
    Contact.objects.filter(is_read=True).update(isread='yes')
    Contact.objects.filter(is_read=False).update(isread='no')


class Migration(migrations.Migration):

    dependencies = [
        ('hospitals', '0004_alter_contact_contact'),
    ]

    operations = [
        migrations.RunPython(fill_missing_values, migrations.RunPython.noop),

        # --- Renames (values are preserved) --------------------------------
        migrations.RenameField(model_name='doctor', old_name='special', new_name='specialization'),
        migrations.RenameField(model_name='appointment', old_name='date1', new_name='date'),
        migrations.RenameField(model_name='appointment', old_name='time1', new_name='time'),

        # --- New columns ---------------------------------------------------
        migrations.AddField(
            model_name='doctor',
            name='email',
            field=models.EmailField(blank=True, max_length=254),
        ),
        migrations.AddField(
            model_name='doctor',
            name='consultation_fee',
            field=models.DecimalField(
                decimal_places=2, default=0, max_digits=8,
                validators=[django.core.validators.MinValueValidator(0)],
            ),
        ),
        migrations.AddField(
            model_name='doctor',
            name='is_available',
            field=models.BooleanField(
                default=True,
                help_text='Untick to hide this doctor from new appointment bookings.',
            ),
        ),
        migrations.AddField(
            model_name='doctor',
            name='created_at',
            field=models.DateTimeField(default=django.utils.timezone.now, editable=False),
        ),
        migrations.AddField(
            model_name='patient',
            name='age',
            field=models.PositiveIntegerField(
                blank=True, null=True,
                validators=[
                    django.core.validators.MinValueValidator(0),
                    django.core.validators.MaxValueValidator(130),
                ],
            ),
        ),
        migrations.AddField(
            model_name='patient',
            name='blood_group',
            field=models.CharField(
                blank=True, max_length=3,
                choices=[('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'),
                         ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-')],
            ),
        ),
        migrations.AddField(
            model_name='patient',
            name='email',
            field=models.EmailField(blank=True, max_length=254),
        ),
        migrations.AddField(
            model_name='patient',
            name='created_at',
            field=models.DateTimeField(default=django.utils.timezone.now, editable=False),
        ),
        migrations.AddField(
            model_name='appointment',
            name='reason',
            field=models.CharField(blank=True, max_length=255),
        ),
        migrations.AddField(
            model_name='appointment',
            name='status',
            field=models.CharField(
                default='Scheduled', max_length=10,
                choices=[('Scheduled', 'Scheduled'), ('Completed', 'Completed'),
                         ('Cancelled', 'Cancelled')],
            ),
        ),
        migrations.AddField(
            model_name='appointment',
            name='created_at',
            field=models.DateTimeField(default=django.utils.timezone.now, editable=False),
        ),

        # --- Changed column types ------------------------------------------
        migrations.AlterField(
            model_name='doctor',
            name='name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='doctor',
            name='specialization',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='doctor',
            name='mobile',
            field=models.CharField(max_length=20, validators=[hospitals.models.phone_validator]),
        ),
        migrations.AlterField(
            model_name='patient',
            name='name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='patient',
            name='gender',
            field=models.CharField(
                max_length=10,
                choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')],
            ),
        ),
        migrations.AlterField(
            model_name='patient',
            name='mobile',
            field=models.CharField(max_length=20, validators=[hospitals.models.phone_validator]),
        ),
        migrations.AlterField(
            model_name='patient',
            name='address',
            field=models.CharField(max_length=255),
        ),
        migrations.AlterField(
            model_name='appointment',
            name='doctor',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='appointments', to='hospitals.doctor',
            ),
        ),
        migrations.AlterField(
            model_name='appointment',
            name='patient',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='appointments', to='hospitals.patient',
            ),
        ),
        migrations.AlterField(
            model_name='contact',
            name='name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='contact',
            name='contact',
            field=models.CharField(max_length=20),
        ),
        migrations.AlterField(
            model_name='contact',
            name='email',
            field=models.EmailField(max_length=100),
        ),
        migrations.AlterField(
            model_name='contact',
            name='subject',
            field=models.CharField(max_length=150),
        ),
        migrations.AlterField(
            model_name='contact',
            name='message',
            field=models.TextField(max_length=1000),
        ),
        migrations.AlterField(
            model_name='contact',
            name='msgdate',
            field=models.DateField(default=django.utils.timezone.localdate),
        ),

        # --- "yes"/"no" text becomes a real true/false column ---------------
        migrations.AddField(
            model_name='contact',
            name='is_read',
            field=models.BooleanField(default=False),
        ),
        migrations.RunPython(copy_isread_to_boolean, copy_boolean_to_isread),
        migrations.RemoveField(model_name='contact', name='isread'),

        # --- Default sort order and the anti-double-booking rule ------------
        migrations.AlterModelOptions(name='doctor', options={'ordering': ['name']}),
        migrations.AlterModelOptions(name='patient', options={'ordering': ['name']}),
        migrations.AlterModelOptions(name='appointment', options={'ordering': ['-date', '-time']}),
        migrations.AlterModelOptions(
            name='contact',
            options={'ordering': ['-msgdate', '-id'], 'verbose_name': 'Contact message'},
        ),
        migrations.AddConstraint(
            model_name='appointment',
            constraint=models.UniqueConstraint(
                condition=models.Q(('status', 'Cancelled'), _negated=True),
                fields=('doctor', 'date', 'time'),
                name='unique_active_doctor_slot',
            ),
        ),
    ]
