from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User, Group
from django.contrib.auth import logout
from .forms import CustomUserChangeForm, UserList, GroupForm

def group_list(request):
    if not request.user.is_staff:
        return render(request, '403e.html')
    groups = Group.objects.all()
    return render(request, 'group_list.html', {'groups': groups})

def group_create(request):
    if not request.user.is_staff:
        return render(request, '403e.html')
    if request.method == 'POST':
        form = GroupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('group_list')
    else:
        form = GroupForm()
    return render(request, 'group_form.html', {'form': form})

def group_edit(request, pk):
    if not request.user.is_staff:
        return render(request, '403e.html')
    group = get_object_or_404(Group, pk=pk)
    if request.method == 'POST':
        form = GroupForm(request.POST, instance=group)
        if form.is_valid():
            form.save()
            return redirect('group_list')
    else:
        form = GroupForm(instance=group)
    return render(request, 'group_form.html', {'form': form})

def group_delete(request, pk):
    group = get_object_or_404(Group, pk=pk)
    group.delete()
    return redirect('group_list')

def has_permission(user, perm):
    if user.is_superuser:
        return True
    return perm in user.get_all_permissions()

def get_user_permissions(user):
    if user.is_superuser:
        return ['all_permissions']
    return user.get_all_permissions()

def GetAdminUserList(request):
    if not (has_permission(request.user, 'auth.view_user') or request.user.is_staff):
        return render(request, '403.html')
    users_with_data = []
    users = User.objects.all().order_by('id')
    for user in users:
        permissions = get_user_permissions(user)
        groups = [g.name for g in user.groups.all()]
        users_with_data.append({
            'user': user,
            'permissions': permissions,
            'groups': groups,
        })
    div_keep_no = UserList()
    context = {
        'users': users_with_data,
        'form': div_keep_no,
        'who': request.user,
        'is_delete': has_permission(request.user, 'auth.delete_user'),
        'is_add': has_permission(request.user, 'auth.add_user') or request.user.is_staff,
        'is_update': has_permission(request.user, 'auth.change_user') or request.user.is_staff,
    }
    return render(request, 'index.html', context)

def AddAdminUser(request):
    if not (has_permission(request.user, 'auth.add_user') or request.user.is_staff):
        return render(request, '403e.html')
    if request.method == 'POST':
        form = CustomUserChangeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('get')
    else:
        form = CustomUserChangeForm()
    return render(request, 'create.html', {'form': form})

def UpdateAdminUser(request, id):
    if not (has_permission(request.user, 'auth.change_user') or request.user.is_staff):
        return render(request, '403e.html')
    user_to_update = get_object_or_404(User, id=id)
    if request.user.id == id and not request.user.is_superuser:
        return render(request, '403e.html')
    if user_to_update.is_superuser and not request.user.is_superuser:
        return render(request, '403e.html')
    if request.method == "POST":
        form = CustomUserChangeForm(request.POST, instance=user_to_update)
        if form.is_valid():
            form.save()
            return redirect('get')
    else:
        form = CustomUserChangeForm(instance=user_to_update)
    return render(request, 'create.html', {'form': form, 'div_keep': user_to_update})

def DeleteAdminUser(request, id):
    if not has_permission(request.user, 'auth.delete_user'):
        return render(request, '403e.html')
    user_to_delete = get_object_or_404(User, id=id)
    if request.user.id == id:
        return render(request, '403e.html')
    user_to_delete.delete()
    return redirect('get')

def LogautAdminUser(request):
    logout(request)
    return redirect('login')

def dashboard_redirect(request):
    if request.user.is_staff or request.user.has_perm('auth.view_user'):
        return redirect('get')
    else:
        return redirect('shop:shop')