from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# Create your models here.
# class MyAccountManager(BaseUserManager):
#      def create_user(self, email, username, first_name, last_name, password=None):
#          if not email:
#              raise ValueError('Users must have an email adresse')
#          if not username:
#              raise ValueError('Users must have a username')
#          if not first_name:
#              raise ValueError('Users must have a first name') 
#          if not last_name:
#              raise ValueError('Users must have a last name')
         
#          user = self.model(
#              emali = self.normalize_email(email),
#              username = username,
#              first_name = first_name,
#              last_name = last_name,

#          )

#          user.set_password(password)
#          user.save(using=self._db)
#          return user
     
#      def create_superuser(self, email, username, first_name, last_name, password):
#          user = self.create_user(
        
#                 email = self.normalize_email(email),
#                 username = username,
#                 first_name = first_name,
#                 password = password,
#                 last_name = last_name,
               
#          )
#          user.is_admin = True
#          user.is_active = True
#          user.is_staff = True
#          user.is_superadmin = True
#          user.save(using=self._db)
#          return user

class MyAccountManager(BaseUserManager):
    def create_user(self, email, username, first_name, last_name, password=None):
        """Crée un utilisateur standard avec email, username, prénom, nom."""
        if not email:
            raise ValueError('L’adresse email est obligatoire')
        if not username:
            raise ValueError('Le nom d’utilisateur est obligatoire')
        if not first_name:
            raise ValueError('Le prénom est obligatoire')
        if not last_name:
            raise ValueError('Le nom est obligatoire')
        
        email = self.normalize_email(email)
        user = self.model(
            email=email,
            username=username,
            first_name=first_name,
            last_name=last_name
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, first_name, last_name, password):
        """Crée un superutilisateur avec tous les droits."""
        user = self.create_user(
            email=email,
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=password
        )
        user.is_admin = True
        user.is_active = True
        user.is_staff = True
        user.is_superadmin = True
        user.is_superuser = True  # Important pour les permissions Django
        user.save(using=self._db)
        return user
    



class Account(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)  # ← ICI
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    phone_number = models.CharField(max_length=50)
    date_joined = models.DateTimeField(default=timezone.now)

    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    objects = MyAccountManager()

    def __str__(self):
        return self.email
    
    def has_perm(self, perm, adj=None):
        return self.is_admin
    
    def has_module_perms(self, add_label):
        return True

                               
         

# class Account(AbstractBaseUser):
#     first_name = models.CharField(max_length=50)
#     last_name = models.CharField(max_length=50)
#     user_name = models.CharField(max_length=50, unique=True)
#     email = models.EmailField(max_length=50, unique=True)
#     phone_number = models.CharField(max_length=50)

#     date_joined = models.DateTimeField(auto_now=True) 
#     last_login = models.DateTimeField(auto_now=True)
#     is_admin = models.BooleanField(default=False) 
#     is_staff = models.BooleanField(default=False)
#     is_active = models.BooleanField(default=True) 
#     is_superadmin = models.BooleanField(default=False)  

#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

#     objects = MyAccountManager()

#     def __str__(self):
#         return self.email
    
#     def has_perm(self, perm, adj=None):
#         return self.is_admin
    
#     def has_module_perms(self, add_label):
#         return True
    

# class Account(AbstractBaseUser, PermissionsMixin):
#     email = models.EmailField(unique=True)
#     first_name = models.CharField(max_length=30, blank=True)
#     last_name = models.CharField(max_length=30, blank=True)
#     is_active = models.BooleanField(default=True)
#     is_staff = models.BooleanField(default=False)
#     date_joined = models.DateTimeField(auto_now=True)

#     USERNAME_FIELD = "email"  # Important : on dit à Django que c'est le champ unique
#     REQUIRED_FIELDS = []  # Ce que `createsuperuser` demandera en plus de l'email

#     objects = MyAccountManager()

#     def __str__(self):
#         return self.email    