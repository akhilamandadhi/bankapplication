from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import (
    AccountForm, DepositForm, WithdrawForm, BalanceForm,
    TransferForm, CloseAccountForm
)
from .models import Account

def base(request):
    return render(request, 'bankapp/base.html')

# -------------------------------
# Home Page
# -------------------------------
def home(request):
    return render(request, 'bankapp/home.html')

# -------------------------------
# New Account
# -------------------------------
def new_account(request):
    if request.method == "POST":
        form = AccountForm(request.POST)
        if form.is_valid():
            account = form.save()
            messages.success(request, "Account created successfully!")
            return redirect('new_account')
    else:
        form = AccountForm()
    return render(request, "bankapp/new_account.html", {"form": form})

# -------------------------------
# Deposit
# -------------------------------
def deposit(request):
    account = None
    previous_balance = None
    deposited_amount = None
    new_balance = None

    if request.method == 'POST':
        form = DepositForm(request.POST)
        if form.is_valid():
            acc_no = form.cleaned_data['acc_no']
            amount = form.cleaned_data['amount']
            try:
                account = Account.objects.get(account_no=acc_no)
                previous_balance = account.balance  # store before deposit

                account.balance += amount
                account.save()

                deposited_amount = amount
                new_balance = account.balance

                messages.success(request, f"${amount} deposited successfully!")
            except Account.DoesNotExist:
                messages.error(request, "Invalid account number.")
    else:
        form = DepositForm()

    return render(request, 'bankapp/deposit.html', {
        'form': form,
        'account': account,
        'previous_balance': previous_balance,
        'deposited_amount': deposited_amount,
        'new_balance': new_balance,
    })

# -------------------------------
# Withdraw
# -------------------------------
def withdraw(request):
    # Step 1: initialize variables
    account = None
    previous_balance = None
    withdrawn_amount = None
    new_balance = None

    if request.method == 'POST':
        form = WithdrawForm(request.POST)
        if form.is_valid():
            acc_no = form.cleaned_data['acc_no']
            amount = form.cleaned_data['amount']
            try:
                account = Account.objects.get(account_no=acc_no)
                previous_balance = account.balance  # before withdrawal

                if account.balance >= amount:
                    account.balance -= amount
                    account.save()

                    withdrawn_amount = amount
                    new_balance = account.balance

                    messages.success(request, f"${amount} withdrawn successfully!")
                else:
                    messages.error(request, "Insufficient balance.")
            except Account.DoesNotExist:
                messages.error(request, "Invalid account number.")
    else:
        form = WithdrawForm()

    # Step 3: pass all variables safely
    return render(request, 'bankapp/withdraw.html', {
        'form': form,
        'account': account,
        'previous_balance': previous_balance,
        'withdrawn_amount': withdrawn_amount,
        'new_balance': new_balance,
    })

# -------------------------------
# Balance Enquiry
# -------------------------------
def balance(request):
    account = None
    if request.method == 'POST':
        form = BalanceForm(request.POST)
        if form.is_valid():
            acc_no = form.cleaned_data['acc_no']
            try:
                account = Account.objects.get(account_no=acc_no)
            except Account.DoesNotExist:
                messages.error(request, "Invalid account number.")
    else:
        form = BalanceForm()
    return render(request, 'bankapp/balance.html', {'form': form, 'account': account})

# -------------------------------
# Transfer Money
# -------------------------------
def transfer(request):
    sender_account = receiver_account = None
    prev_sender_balance = new_sender_balance = transferred_amount = None
    prev_receiver_balance = new_receiver_balance = None

    if request.method == 'POST':
        form = TransferForm(request.POST)
        if form.is_valid():
            from_acc = form.cleaned_data['from_acc']
            to_acc = form.cleaned_data['to_acc']
            amount = form.cleaned_data['amount']
            try:
                sender_account = Account.objects.get(account_no=from_acc)
                receiver_account = Account.objects.get(account_no=to_acc)

                prev_sender_balance = sender_account.balance
                prev_receiver_balance = receiver_account.balance

                if sender_account.balance >= amount:
                    sender_account.balance -= amount
                    receiver_account.balance += amount
                    sender_account.save()
                    receiver_account.save()

                    transferred_amount = amount
                    new_sender_balance = sender_account.balance
                    new_receiver_balance = receiver_account.balance

                    messages.success(request, f"${amount} transferred successfully!")
                else:
                    messages.error(request, "Insufficient balance in sender account.")
            except Account.DoesNotExist:
                messages.error(request, "Invalid account number(s).")
    else:
        form = TransferForm()

    return render(request, 'bankapp/transfer.html', {
        'form': form,
        'sender_account': sender_account,
        'receiver_account': receiver_account,
        'prev_sender_balance': prev_sender_balance,
        'transferred_amount': transferred_amount,
        'new_sender_balance': new_sender_balance,
        'prev_receiver_balance': prev_receiver_balance,
        'new_receiver_balance': new_receiver_balance,
    })

# -------------------------------
# Close Account
# -------------------------------
def close_account(request):
    account = None
    if request.method == 'POST':
        form = CloseAccountForm(request.POST)
        if form.is_valid():
            acc_no = form.cleaned_data['acc_no']
            try:
                account = Account.objects.get(account_no=acc_no)
                account.delete()
                messages.success(request, "Account closed successfully!")
            except Account.DoesNotExist:
                messages.error(request, "Invalid account number.")
    else:
        form = CloseAccountForm()
    return render(request, 'bankapp/close_account.html', {'form': form})

def about_us(request):
    return render(request, 'bankapp/about_us.html')
