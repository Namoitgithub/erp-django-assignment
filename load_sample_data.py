from django.contrib.auth.models import User
from core.models import Department, Employee, Project
from datetime import date

# create departments
d1, _ = Department.objects.get_or_create(name='Engineering')
d2, _ = Department.objects.get_or_create(name='HR')

# create users
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin','admin@example.com','adminpass')
else:
    admin = User.objects.get(username='admin')

if not User.objects.filter(username='manager1').exists():
    m1 = User.objects.create_user('manager1','m1@example.com','managerpass', first_name='Manager', last_name='One')
else:
    m1 = User.objects.get(username='manager1')

if not User.objects.filter(username='emp1').exists():
    e1 = User.objects.create_user('emp1','e1@example.com','emppass', first_name='Emp', last_name='One')
else:
    e1 = User.objects.get(username='emp1')

# create employees
Employee.objects.get_or_create(user=admin, defaults={'department':d1,'role':'admin','salary':100000})
Employee.objects.get_or_create(user=m1, defaults={'department':d1,'role':'manager','salary':80000})
Employee.objects.get_or_create(user=e1, defaults={'department':d1,'role':'employee','salary':40000})

# create project
p, _ = Project.objects.get_or_create(name='Project Alpha', description='Sample project', start_date=date.today())
emp = Employee.objects.get(user__username='emp1')
p.members.add(emp)
print('Sample data created.')
