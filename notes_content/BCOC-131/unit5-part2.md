# **UNIT 5 PART 2: LEDGER (Complete with Full Example)**

## **SECTION 1: WHAT IS LEDGER?**

### **Definition:**

**Ledger** = A book containing **all accounts** affected by business transactions. Also called **"Book of Final Entry"** or **"Principal Book of Accounts."**

### **Why Ledger is Needed:**

**Problem with Journal:**

```
Journal records all transactions chronologically (date-wise)
But doesn't show net effect on each account

Example: If Ajay appears 10 times in journal (purchases, sales, returns, payments),
where's his TOTAL balance? Need to find 10 entries! ❌
```

**Solution - Ledger:**

```
Ledger collects ALL transactions for each account in ONE place
Now I can see Ajay's total balance immediately! ✅
```


***

### **Difference: Journal vs Ledger**

| Aspect | Journal | Ledger |
| :-- | :-- | :-- |
| **Order** | Chronological (date-wise) | By account |
| **Purpose** | Record transactions | Classify transactions |
| **View** | Full transaction picture | Individual account picture |
| **Called** | Book of Prime Entry | Book of Final Entry |
| **Shows** | "What happened?" | "Current balance of each account?" |


***

## **SECTION 2: FORM OF LEDGER ACCOUNT (T-ACCOUNT)**

**Ledger account looks like letter "T":**

```
                    NAME OF ACCOUNT (e.g., Cash A/c)
                             
             Dr. (Debit Side)     |     Cr. (Credit Side)
        
Date  | Particulars | F | Amount  |  Date | Particulars | F | Amount
      |             |   |         |       |             |   |
      |             |   |         |       |             |   |
```

**Real Format:**

```
                            CASH ACCOUNT
                        Dr.             |              Cr.
----------------------------------------|------------------------------------
Date | Particulars | Folio | Amount Rs. | Date | Particulars | Folio | Amount Rs.
----------------------------------------|------------------------------------
2025 |             |       |            | 2025 |             |       |
Jan 1| To Capital  |   5   | 1,00,000   | Jan 4| By Salary   |   5   | 6,000
   3 | To Sales    |   5   | 6,000      | Jan 8| By Rent     |   5   | 1,000
     |             |       |            |      |             |       |
```

**Columns in Ledger Account:**


| Column | Name | Meaning |
| :-- | :-- | :-- |
| **Date** | When transaction posted | 2025 Jan 1 |
| **Particulars** | Brief description (which account this came from) | "To Capital", "By Salary" |
| **Folio (F)** | Journal page number (cross-reference) | 5, 6 |
| **Amount** | Debit or Credit amount | ₹1,00,000 |


***

## **SECTION 3: POSTING (Moving from Journal to Ledger)**

### **What is Posting?**

**Posting** = Transferring journal entries into respective ledger accounts.

### **How to Post?**

**Step-by-step:**

1. **Take first journal entry**
2. **Find the DEBIT account name** → Post debit amount on Dr. side
3. **Find the CREDIT account name** → Post credit amount on Cr. side
4. **Write journal page number in Folio column**
5. **Write particulars (other account's name)**
6. **Repeat for all entries**

***

### **Posting Example 1 - Simple Entry:**

**Journal Entry:**

```
2025 Jan 1 | Cash A/c Dr. 1,00,000 | To Capital A/c 1,00,000 | (Capital brought in)
```

**Posted to Ledger:**

```
CASH ACCOUNT
Dr.                              |              Cr.
Date | Particulars | F | Amount  | Date | Particulars | F | Amount
2025 | To Capital  | 2 | 1,00,000|
Jan 1|             |   |         |

CAPITAL ACCOUNT  
Dr.                              |              Cr.
Date | Particulars | F | Amount  | Date | Particulars | F | Amount
     |             |   |         | 2025 | By Cash A/c | 2 | 1,00,000
     |             |   |         | Jan 1|             |   |
```

**Key Points:**

- Cash Dr. side gets ₹1,00,000
- Capital Cr. side gets ₹1,00,000
- Particulars written (other account's name)
- Folio = Journal page number (2)

***

## **SECTION 4: COMPLETE 12-ENTRY EXAMPLE (Journal to Ledger)**

Let me take a **business with 12 transactions** and show you the complete process!

***

### **BUSINESS: ABC Retail Store**

**Owner: Ashok**
**January 2025**


| Date | Transaction | Amount |
| :-- | :-- | :-- |
| Jan 1 | Started business with cash ₹1,00,000 |  |
| Jan 2 | Bought goods from Ram (credit) | ₹35,000 |
| Jan 3 | Cash sales | ₹6,000 |
| Jan 4 | Purchased furniture (cash) | ₹6,000 |
| Jan 7 | Bought goods from Gautam (credit) | ₹18,000 |
| Jan 8 | Paid advertisement (cash) | ₹1,000 |
| Jan 10 | Cash sales | ₹5,000 |
| Jan 13 | Sold goods to Venkat (credit) | ₹6,000 |
| Jan 14 | Venkat returned goods | ₹400 |
| Jan 19 | Paid Ram (cash) | ₹18,000 |
| Jan 26 | Received from Venkat (cash) | ₹3,000 |
| Jan 31 | Paid salary (cash) | ₹5,000 |


***

### **STEP 1: JOURNAL ENTRIES**

```
JOURNAL OF ABC RETAIL STORE

2025            Cash A/c              Dr.      1,00,000
Jan 1         To Capital A/c                              1,00,000
             (Capital brought in)

2025            Purchases A/c         Dr.      35,000
Jan 2         To Ram A/c                                  35,000
             (Goods purchased on credit)

2025            Cash A/c              Dr.      6,000
Jan 3         To Sales A/c                                6,000
             (Cash sales)

2025            Furniture A/c         Dr.      6,000
Jan 4         To Cash A/c                                 6,000
             (Furniture purchased)

2025            Purchases A/c         Dr.      18,000
Jan 7         To Gautam A/c                               18,000
             (Goods purchased on credit)

2025            Advertisement A/c     Dr.      1,000
Jan 8         To Cash A/c                                 1,000
             (Advertisement paid)

2025            Cash A/c              Dr.      5,000
Jan 10        To Sales A/c                                5,000
             (Cash sales)

2025            Venkat A/c            Dr.      6,000
Jan 13        To Sales A/c                                6,000
             (Goods sold on credit)

2025            Returns Inward A/c    Dr.      400
Jan 14        To Venkat A/c                               400
             (Goods returned by customer)

2025            Ram A/c               Dr.      18,000
Jan 19        To Cash A/c                                 18,000
             (Paid on account)

2025            Cash A/c              Dr.      3,000
Jan 26        To Venkat A/c                               3,000
             (Cash received on account)

2025            Salary A/c            Dr.      5,000
Jan 31        To Cash A/c                                 5,000
             (Salary paid)
```


***

### **STEP 2: POSTING TO LEDGER**

Now I'll post each entry to their respective accounts:

***

#### **CASH ACCOUNT**

```
                            CASH ACCOUNT
                            
                        Dr.             |              Cr.
------------------------------------------------------------------------------
Date | Particulars        | F | Amount  | Date  | Particulars     | F | Amount
------------------------------------------------------------------------------
2025 |                    |   |         | 2025  |                 |   |
Jan 1| To Capital         | 1 | 1,00,000| Jan 4 | By Furniture    | 1 | 6,000
   3 | To Sales           | 1 | 6,000   | Jan 8 | By Advertisement| 1 | 1,000
  10 | To Sales           | 1 | 5,000   | Jan 19| By Ram          | 1 | 18,000
  26 | To Venkat          | 1 | 3,000   | Jan 31| By Salary       | 1 | 5,000
     |                    |   |         |       |                 |   |
```

**Posting Notes:**

- Entry on Jan 1: Dr. side (Cash comes in from Capital)
- Entry on Jan 3: Dr. side (Cash comes in from Sales)
- Entry on Jan 4: Cr. side (Cash goes out to buy Furniture)
- Entry on Jan 8: Cr. side (Cash goes out for Advertisement)
- Entry on Jan 19: Cr. side (Cash goes out to pay Ram)
- Entry on Jan 26: Dr. side (Cash comes in from Venkat)
- Entry on Jan 31: Cr. side (Cash goes out for Salary)

***

#### **CAPITAL ACCOUNT**

```
                        CAPITAL ACCOUNT
                    Dr.                      Cr.
-----------------------------------|---------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|---------------------------------------
     |                |   |        | 2025 |                  |   |
     |                |   |        | Jan 1| By Cash          | 1 | 1,00,000
```


***

#### **PURCHASES ACCOUNT**

```
                        PURCHASES ACCOUNT
                    Dr.                      Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|---------------------------------------
2025 |                |   |        |      |                  |   |
Jan 2| To Ram         | 1 | 35,000 |      |                  |   |
Jan 7| To Gautam      | 1 | 18,000 |      |                  |   |
```


***

#### **SALES ACCOUNT**

```
                        SALES ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|---------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
     |                |   |        | 2025 |                  |   |
     |                |   |        | Jan 3| By Cash          | 1 | 6,000
     |                |   |        | Jan 10| By Cash         | 1 | 5,000
     |                |   |        | Jan 13| By Venkat       | 1 | 6,000
```


***

#### **FURNITURE ACCOUNT**

```
                        FURNITURE ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        |      |                  |   |
Jan 4| To Cash        | 1 | 6,000  |      |                  |   |
```


***

#### **RAM ACCOUNT** (Personal - Creditor)

```
                        RAM ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        | 2025 |                  |   |
Jan 19| To Cash       | 1 | 18,000 | Jan 2| By Purchases    | 1 | 35,000
```


***

#### **GAUTAM ACCOUNT** (Personal - Creditor)

```
                        GAUTAM ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
     |                |   |        | 2025 |                  |   |
     |                |   |        | Jan 7| By Purchases     | 1 | 18,000
```


***

#### **ADVERTISEMENT ACCOUNT** (Nominal - Expense)

```
                        ADVERTISEMENT ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        |      |                  |   |
Jan 8| To Cash        | 1 | 1,000  |      |                  |   |
```


***

#### **VENKAT ACCOUNT** (Personal - Debtor)

```
                        VENKAT ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        | 2025 |                  |   |
Jan 13| To Sales      | 1 | 6,000  | Jan 14| By Returns      | 1 | 400
Jan 26| By Cash (recv)| 1 | (no entry here, it's Cr.)        |   |
                      |   |        | Jan 26| By Cash         | 1 | 3,000
```

**Correction for Venkat (better format):**

```
                        VENKAT ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        | 2025 |                  |   |
Jan 13| To Sales      | 1 | 6,000  | Jan 14| By Returns      | 1 | 400
     |                |   |        | Jan 26| By Cash         | 1 | 3,000
```


***

#### **RETURNS INWARD ACCOUNT** (Nominal - Income type)

```
                        RETURNS INWARD ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        |      |                  |   |
Jan 14| To Venkat     | 1 | 400    |      |                  |   |
```


***

#### **SALARY ACCOUNT** (Nominal - Expense)

```
                        SALARY ACCOUNT
                    Dr.            |          Cr.
-----------------------------------|--------------------------------------
Date | Particulars    | F | Amount | Date | Particulars      | F | Amount
-----------------------------------|--------------------------------------
2025 |                |   |        |      |                  |   |
Jan 31| To Cash       | 1 | 5,000  |      |                  |   |
```


***

## **SECTION 5: BALANCING LEDGER ACCOUNTS**

**Balancing** = Finding the **net balance** (Debit or Credit) of each account.

### **Method:**

**Step 1:** Add all amounts on **Debit side** → Total Dr.
**Step 2:** Add all amounts on **Credit side** → Total Cr.
**Step 3:** Find difference = **Balance**
**Step 4:** Write balance on smaller side to make both sides equal

***

### **Balancing Example 1: CASH ACCOUNT**

```
CASH ACCOUNT
                    Dr.                          Cr.
Date | Particulars | F | Amount  | Date  | Particulars     | F | Amount
Jan 1| To Capital  | 1 | 100,000 | Jan 4 | By Furniture    | 1 | 6,000
   3 | To Sales    | 1 | 6,000   | Jan 8 | By Advertise    | 1 | 1,000
  10 | To Sales    | 1 | 5,000   | Jan 19| By Ram          | 1 | 18,000
  26 | To Venkat   | 1 | 3,000   | Jan 31| By Salary       | 1 | 5,000
------------------------------------------------------------------------
     | Total       |   | 114,000 |       | Total           |   | 30,000
     | By Balance  |   | -       |       |                 |   | 84,000
-----------------------------------------------------------------------
     | Carried Fwd |   | 114,000 |       |                 |   | 114,000
```

**Calculation:**

- Total Dr. = 100,000 + 6,000 + 5,000 + 3,000 = **₹114,000**
- Total Cr. = 6,000 + 1,000 + 18,000 + 5,000 = **₹30,000**
- Difference = 114,000 - 30,000 = **₹84,000** (Debit balance)

**Interpretation:** Business has **₹84,000 cash on hand** at month end. ✅

***

### **Balancing Example 2: RAM ACCOUNT** (Personal Account)

```
RAM ACCOUNT
                    Dr.                      Cr.
Date  | Particulars | F | Amount | Date | Particulars     | F | Amount
Jan 19| To Cash     | 1 | 18,000 | Jan 2| By Purchases    | 1 | 35,000
────────────────────────────────────────────────────────────────────────
      | Total       |   | 18,000 |      | Total           |   | 35,000
      |             |   |        |      | By Balance      |   | 17,000
────────────────────────────────────────────────────────────────────────
      |             |   | 18,000 |      | Carried Fwd     |   | 35,000
```

**Calculation:**

- Total Dr. = 18,000
- Total Cr. = 35,000
- Difference = 35,000 - 18,000 = **₹17,000** (Credit balance)

**Interpretation:** We still **owe Ram ₹17,000** (creditor balance). ✅

***

### **Balancing Example 3: SALES ACCOUNT** (Nominal Account)

```
SALES ACCOUNT
                    Dr.                      Cr.
Date | Particulars | F | Amount | Date  | Particulars     | F | Amount
     |             |   |        | Jan 3 | By Cash         | 1 | 6,000
     |             |   |        | Jan 10| By Cash         | 1 | 5,000
     |             |   |        | Jan 13| By Venkat       | 1 | 6,000
------------------------------------------------------------------------
     | Total       |   | -      |       | Total           |   | 17,000
     | By Balance  |   | 17,000 |       |                 |   |
------------------------------------------------------------------------
     | Carried Fwd |   | 17,000 |       |                 |   | 17,000
```

**Calculation:**

- Total Dr. = 0
- Total Cr. = 6,000 + 5,000 + 6,000 = **₹17,000**
- Difference = 17,000 - 0 = **₹17,000** (Credit balance)

**Interpretation:** Total sales in January = **₹17,000**. ✅

***

## **SECTION 6: SIGNIFICANCE OF BALANCE**

**What do the balances tell us?**


| Account | Balance | Meaning |
| :-- | :-- | :-- |
| **Cash** | ₹84,000 (Dr.) | Cash in hand |
| **Capital** | ₹1,00,000 (Cr.) | Owner's investment |
| **Purchases** | ₹53,000 (Dr.) | Cost of goods purchased |
| **Sales** | ₹17,000 (Cr.) | Revenue from sales |
| **Furniture** | ₹6,000 (Dr.) | Asset value |
| **Ram A/c** | ₹17,000 (Cr.) | Amount owed to Ram (liability) |
| **Venkat A/c** | ₹2,600 (Dr.) | Amount Venkat owes us (asset) |
| **Salary** | ₹5,000 (Dr.) | Expense incurred |
| **Advertisement** | ₹1,000 (Dr.) | Expense incurred |
| **Returns Inward** | ₹400 (Dr.) | Goods returned by customers |


***

## **SECTION 7: TRIAL BALANCE (Error Detection)**

**Trial Balance** = A list of **all ledger balances** to verify that **Total Debits = Total Credits**.

### **Why Trial Balance?**

Every journal entry has: Debit = Credit
↓
So, Total of all Debits = Total of all Credits
↓
If not equal → **Error in posting or balancing!** ⚠️

***

### **How to Prepare Trial Balance:**

**Step 1:** Balance all ledger accounts (find Dr./Cr. balance)
**Step 2:** List all accounts with their balances
**Step 3:** Total Debit column and Credit column
**Step 4:** Check if totals match!

***

### **Trial Balance for ABC Retail Store (Jan 31, 2025):**

```
ABC RETAIL STORE
TRIAL BALANCE AS AT 31ST JANUARY 2025

                        Dr. (₹)      Cr. (₹)
────────────────────────────────────────────
Cash Account            84,000
Capital Account                       1,00,000
Purchases Account       53,000
Sales Account                         17,000
Furniture Account       6,000
Ram Account                           17,000
Gautam Account                        18,000
Advertisement Account   1,000
Venkat Account          2,600
Salary Account          5,000
Returns Inward Account  400
────────────────────────────────────────────
TOTAL                   1,52,000      1,52,000
════════════════════════════════════════════
```

**Calculation Check:**

- **Total Debits** = 84,000 + 53,000 + 6,000 + 1,000 + 2,600 + 5,000 + 400 = **₹1,52,000** ✅
- **Total Credits** = 1,00,000 + 17,000 + 17,000 + 18,000 = **₹1,52,000** ✅
- **Match?** YES! No errors in recording/posting ✅

***

## **SECTION 8: COMMON POSTING MISTAKES \& HOW TO AVOID**

| Mistake | Example | Correct Way |
| :-- | :-- | :-- |
| ❌ Posting debit to credit side | Posted Dr. entry on Cr. side of account | Always check debit goes to Dr. side |
| ❌ Wrong account name | Posted to "Cash" instead of "Bank" | Verify account name matches journal |
| ❌ Wrong amount | Posted ₹5000 instead of ₹50,000 | Double-check journal entry amount |
| ❌ Missing folio number | Didn't write journal page number | Always fill folio column |
| ❌ No particulars written | Left particulars blank | Write other account name briefly |
| ❌ Not balancing accounts | Didn't find balance before TB | Always balance ALL accounts |


***

## **KEY FORMULAS** ✅

```
Posting: Journal Entry → Respective Ledger Accounts

Balancing: 
- Total Dr. - Total Cr. = Balance
- If Dr. > Cr. → Debit Balance
- If Cr. > Dr. → Credit Balance

Trial Balance:
- Total Debits must = Total Credits
- If not → Error somewhere in posting/balancing
```


***

## **YOUR CHECKLIST** ✅

After this lesson, can you:

✅ Explain what Ledger is?
✅ Write a T-Account format?
✅ Post journal entries to ledger?
✅ Balance a ledger account?
✅ Prepare a trial balance?
✅ Spot errors using trial balance?
✅ Interpret account balances?