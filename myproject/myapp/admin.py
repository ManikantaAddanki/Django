from django.contrib import admin

# Register your models here.


from myapp.models import details 

class emp_admin(admin.ModelAdmin):
    list_display = ['emp_id','emp_name','email','salary','join_date']
    ordering = ['emp_id']                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                

admin.site.register(details,emp_admin)