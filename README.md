# EMD Management for ERPNext

Track the Earnest Money Deposits (EMD) you pay for tenders in ERPNext, with the journal entries for paid, refunded and forfeited deposits, a Due status and weekly refund reminders.

Full guide with screenshots: [EMD Management for ERPNext](https://finbyz.tech/erpnext/apps/emd-management-erpnext). Also on [Frappe Cloud Marketplace](https://cloud.frappe.io/marketplace/apps/emd_management).

## Who it is for

Companies that bid on tenders and pay an Earnest Money Deposit, also called bid security, to the organisation that issues the tender. Contractors, suppliers to government bodies and project firms often have many deposits open at once, each with its own due date, and the money sits with the issuer until it is refunded or forfeited.

Standard ERPNext has no document for a tender deposit. Teams post a Journal Entry by hand and keep a separate sheet to remember which deposits are still out, which are overdue and which were refunded. This app gives each deposit its own document, posts the accounting and keeps the status on the record.

## What the app adds

- **EMD document.** A submittable document (naming series `EMD-`) with the tender issuer as Customer, company, posting date, due date, tender name and number, amount, extra charges, payment mode, reference number and date, cost center, currency, and the issuer's address and contact.
- **Journal Entry on payment.** On submit the app posts a Journal Entry of the new voucher type "EMD Entry" (naming series `<company abbr>/EMDJV/`). It debits the Deposit Account against the customer, debits the Expense Account for any extra charges, and credits the Bank Account for the total.
- **Opening deposits.** Set Is Opening to Yes for deposits paid before you started on ERPNext. The entry is then posted as an opening entry against the `Temporary Opening - <company abbr>` account, with no bank or charges.
- **Refund with interest.** Tick Returned and enter the return date, the account that received the money, and any interest with its income account. The app posts the return entry and sets the status to Refunded.
- **Forfeiture.** Tick Forfeited and choose a write-off account. The app writes the deposit off and sets the status to Forfeited.
- **Undo buttons.** Cancel Return and Cancel Forfeited reverse the return or write-off entry and put the EMD back to Paid or Due.
- **Status and list colours.** Each EMD is Paid, Due, Refunded or Forfeited, shown in colour in the EMD list. A daily job marks an EMD as Due once its due date has passed.
- **Apps screen.** The app shows on the Frappe apps screen with its own logo.
- **Weekly refund reminders.** On a Due EMD, tick Send Weekly Reminder to open the Reminder Setup section: recipient (filled from the contact's email), CC, email template and message. A weekly job emails the issuer with the subject "Refund Of EMD" while the EMD is Due.
- **Journal Entry voucher type.** A patch adds "EMD Entry" to the Journal Entry voucher types of your ERPNext version.

Access is for the System Manager and Accounts Manager roles. The app adds no reports or dashboards. Use the EMD list filters, or ERPNext's General Ledger and Accounts Receivable reports on the deposit account, to see what is outstanding.

## Supported versions

| ERPNext / Frappe | Branch |
| --- | --- |
| Version 16 | `version-16` |
| Version 15 | `version-15` |
| Version 14 | `version-14` |

## Installation

On Frappe Cloud, add the app from the [marketplace listing](https://cloud.frappe.io/marketplace/apps/emd_management).

On your own bench:

```bash
bench get-app https://github.com/finbyz/emd_management --branch version-16
bench --site yoursite install-app emd_management
```

Use `--branch version-15` for ERPNext 15 or `--branch version-14` for ERPNext 14.

## Set up

1. In the Chart of Accounts, create a receivable account for EMD deposits, an expense account for bank charges, an income account for interest and a write-off account.
2. Opening deposits use the `Temporary Opening - <company abbr>` account, and return entries use the cost center `Main - <company abbr>`. Check both exist.
3. The app creates an Email Template called "EMD Reminder" for the refund reminder. Edit its text if you need to.

## First use

1. **Pay the EMD.** Go to EMD, New. Pick the tender issuer as Customer, fill the tender name and number, amount, extra charges, due date, deposit, bank and expense accounts, and the payment reference. Submit. The EMD is Paid and its Journal Entry is linked on the form.

   ![New EMD form](https://user-images.githubusercontent.com/18363620/233315309-290c26b3-83a6-450b-99b1-fe8c2b99d395.gif)

2. **When it is due.** If the due date passes and the money has not come back, the EMD shows as Due. Tick Send Weekly Reminder, check the recipient and message, and update.

   ![EMD with status Due and reminder set up](https://user-images.githubusercontent.com/18363620/233315481-005534c0-05df-481a-b057-5a1a05356fb3.gif)

3. **When it is returned.** Tick Returned, fill the return date, receiving account and any interest, and update. The EMD becomes Refunded.

   ![EMD marked as returned](https://user-images.githubusercontent.com/18363620/233315588-7c33dcb5-7c68-44ff-a3ca-56b9e4c619bc.gif)

4. **If it is forfeited.** Tick Forfeited, pick the write-off account and update. The EMD becomes Forfeited.

   ![EMD marked as forfeited](https://user-images.githubusercontent.com/18363620/233315656-9e4b95b6-f7a9-4b5a-bcff-70f069e76137.gif)

Video walk-through: [How to manage EMD in ERPNext](https://youtu.be/oArobHyygSQ).

## Documentation and support

- Guide: [EMD Management for ERPNext](https://finbyz.tech/erpnext/apps/emd-management-erpnext)
- More open-source apps: [ERPNext apps by FinByz](https://finbyz.tech/erpnext/apps)
- Help with setup or changes: [contact FinByz Tech](https://finbyz.tech/contact)

Built and maintained by [FinByz Tech](https://finbyz.tech/erpnext), an ERPNext partner founded in 2016.

## License

GNU General Public License v3. See [license.txt](license.txt). Copyright FinByz Tech Pvt Ltd.
