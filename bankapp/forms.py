from django import forms
from .models import Account

# Form to create a new account
class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ['name', 'password', 'balance', 'address', 'mobile']
        widgets = {
            'password': forms.PasswordInput()
        }

# Deposit form
class DepositForm(forms.Form):
    acc_no = forms.CharField(label="Account Number", max_length=20)
    amount = forms.DecimalField(label="Amount", max_digits=10, decimal_places=2)

# Withdraw form
class WithdrawForm(forms.Form):
    acc_no = forms.CharField(label="Account Number", max_length=20)
    amount = forms.DecimalField(label="Amount", max_digits=10, decimal_places=2)

# Balance check form
class BalanceForm(forms.Form):
    acc_no = forms.CharField(label="Account Number", max_length=20)

# Transfer form
class TransferForm(forms.Form):
    from_acc = forms.CharField(label="From Account", max_length=20)
    to_acc = forms.CharField(label="To Account", max_length=20)
    amount = forms.DecimalField(label="Amount", max_digits=10, decimal_places=2)

# Close account form
class CloseAccountForm(forms.Form):
    acc_no = forms.CharField(label="Account Number", max_length=20)
