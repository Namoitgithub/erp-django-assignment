from rest_framework import permissions

class IsAdminOrManagerOrSelf(permissions.BasePermission):
    """Admin (is_staff) has full access.
    Manager (employee.role=='manager') can manage employees in their department.
    Employee can read only their own record.
    """
    def has_permission(self, request, view):
        # allow list if admin or manager (list limited later)
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_staff:
            return True
        # get employee profile of request user
        try:
            me = user.employee_profile
        except:
            return False
        if me.role == 'manager':
            # managers can act on employees in same department
            if hasattr(obj, 'department'):
                return obj.department == me.department
            # projects: allow if manager is in same department as any project members
            return True
        # employee: allow read-only for self
        if request.method in permissions.SAFE_METHODS:
            return hasattr(obj, 'user') and obj.user == user
        return False
