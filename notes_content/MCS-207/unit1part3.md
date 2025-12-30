# **PART 5: PHYSICAL DBMS STRUCTURE (What's Inside the DBMS?)**

## **The Big Picture:**

Remember we talked about the **3-Level Architecture** (Logical structure)?

Now let's understand the **Physical Structure** - the actual software components that make the DBMS work.

Think of it like this:

- **3-Level Architecture** = What the database LOOKS LIKE
- **Physical Structure** = How the DBMS is actually BUILT/What components run inside

***

## **🔧 The Main Components of DBMS (Like Internal Organs)**

```
                    ┌─────────────────────────────────────┐
                    │     APPLICATION PROGRAMS & USERS    │
                    │   (Write queries, use the database) │
                    └──────────────┬──────────────────────┘
                                   │
                    ┌──────────────┴──────────────────────┐
                    │      DBMS SOFTWARE COMPONENTS       │
                    │                                     │
                    │  1️⃣  DML PRECOMPILER                │
                    │  2️⃣  DDL COMPILER                   │
                    │  3️⃣  QUERY PROCESSOR                │
                    │  4️⃣  DATABASE MANAGER               │
                    │  5️⃣  FILE MANAGER                   │
                    │  6️⃣  DATABASE ADMINISTRATOR         │
                    │                                     │
                    └──────────────┬──────────────────────┘
                                   │
                    ┌──────────────┴──────────────────────┐
                    │    PHYSICAL STORAGE ON DISK         │
                    │                                     │
                    │  📁 Data Files                      │
                    │  📑 Index Files                     │
                    │  📖 Data Dictionary                 │
                    │                                     │
                    └─────────────────────────────────────┘
```

Let me explain each component in detail:

***

## **Component 1️⃣: DML PRECOMPILER**

**What is it?** A translator that converts DML commands into executable code.

**DML = Data Manipulation Language** (The language for working with data)

**What does DML do?** It's used for:

- Inserting data (adding new records)
- Updating data (changing existing records)
- Deleting data (removing records)
- Retrieving data (searching for records)

**Example DML Commands:**

```sql
INSERT INTO Student VALUES (101, 'Raj Kumar', '456 Main St')
UPDATE Student SET Fee_Status = 'Paid' WHERE Roll_No = 101
DELETE FROM Student WHERE Roll_No = 101
SELECT Name FROM Student WHERE Fee_Status = 'Pending'
```

**What does DML Precompiler do?**

- Takes your DML commands written in application programs
- Translates them into system calls that the DBMS understands
- Coordinates with Query Processor

**Real-World Analogy:**
Like a **translator** converting English to Hindi so that a Hindi speaker understands your question.

***

## **Component 2️⃣: DDL COMPILER**

**What is it?** A compiler that processes DDL statements.

**DDL = Data Definition Language** (The language for defining database structure)

**What does DDL do?** It's used for:

- Creating tables/structures
- Defining data types
- Setting up constraints and rules
- Creating indexes

**Example DDL Commands:**

```sql
CREATE TABLE Student (
    Roll_No INT PRIMARY KEY,
    Name VARCHAR(50),
    Address VARCHAR(100),
    Age INT CHECK (Age >= 18 AND Age <= 70)
)

CREATE INDEX idx_rollno ON Student(Roll_No)
```

**What does DDL Compiler do?**

- Compiles DDL statements
- Creates metadata (data about data)
- Stores metadata in **Data Dictionary** (we'll discuss this later)
- Stores table structures, constraints, access rights

**Real-World Analogy:**
Like **registering a new student** in the university system - creating all the official records and rules.

***

## **Component 3️⃣: QUERY PROCESSOR**

**What is it?** The component that processes and optimizes database queries.

**Think of it as:** The DBMS's "brain" for handling questions/queries

**What does it do?**

1. **Parser:** Checks if your query is correctly written
    - Is the syntax correct?
    - Do the tables exist?
    - Are the columns valid?
2. **Query Optimizer:** Decides the BEST way to execute your query
    - Multiple ways to get the same answer
    - Some ways are FASTER than others
    - Optimizer picks the fastest way
3. **Code Generator:** Converts the optimized query into executable code

**Example:**

**Query:** `SELECT Name FROM Student WHERE Age > 20`

**What Query Processor does:**

- ✅ Checks if Student table exists
- ✅ Checks if Age column exists
- ✅ Decides: Should I read all 1 million records and filter? OR use Age Index?
- ✅ Decides to use Age Index (much faster!)
- ✅ Generates executable code
- ✅ Returns only students with Age > 20

**Why is this important?**
Without optimization, a query on 1 million records could take minutes. With optimization, it takes seconds!

***

## **Component 4️⃣: DATABASE MANAGER** ⭐ (Most Important!)

**What is it?** The "CEO" of the DBMS - controls everything

**Key Responsibilities:**

### **A) Authorization Control (Security Guard 🚨)**

- Checks: "Is this user allowed to access this data?"
- Example: Student can see only their marks, not others' marks
- Verifies user credentials before allowing access


### **B) Command Processor**

- Converts SQL/DML/DDL commands into executable code
- Coordinates with other components


### **C) Integrity Checker (Quality Control Inspector ✓)**

- Checks if data follows all rules before storing
- Examples of rules:
    - Age must be 18-70
    - Marks must be 0-100
    - Email must be unique
    - Salary cannot be negative


### **D) Query Optimizer (Performance Tuner 🚀)**

- Optimizes how queries are executed
- Chooses the fastest execution plan


### **E) Transaction Manager**

- Handles **transactions** (atomic operations)
- A transaction is: Either complete FULLY or not at all
- Example: Bank transfer = Debit from Account A + Credit to Account B
    - Both must happen, or neither should happen (No in-between!)


### **F) Scheduler (Traffic Controller 🚦)**

- When multiple users access database simultaneously
- Scheduler ensures they don't interfere with each other
- Maintains data consistency even with concurrent access


### **G) Recovery Manager (Backup \& Restore 💾)**

- If system crashes, recovers database to consistent state
- Ensures no data is lost


### **H) Buffer Manager (Memory Manager 🧠)**

- Decides which data to keep in RAM (fast) vs Disk (slow)
- Transfers data between memory and disk efficiently
- Similar to your computer's RAM management

***

## **Component 5️⃣: FILE MANAGER**

**What is it?** The component that handles physical file operations

**What does it do?**

- Keeps track of all physical data files
- Manages index files
- Manages metadata files
- Communicates with Operating System

**Why is it needed?**
Operating System's file manager is generic (designed for any file). But DBMS files need special handling.

**Real-World Analogy:**
Like a **warehouse manager** who knows exactly where every box is stored in the warehouse.

***

## **Component 6️⃣: DATABASE ADMINISTRATOR (DBA)** 👨‍💼

**What is it?** Not a software component, but a PERSON/ROLE

**Who is the DBA?**

- A trained professional responsible for managing the database

**What does the DBA do?**


| **Task** | **Explanation** |
| :-- | :-- |
| **Design Database** | Creates the conceptual and physical schemas using DDL |
| **Manage Access** | Gives/removes user permissions to access data |
| **Set Constraints** | Defines rules (Age 18-70, Salary > 0, etc.) |
| **Monitor Performance** | Checks if database is running fast/efficiently |
| **Security** | Ensures only authorized people access sensitive data |
| **Backup \& Recovery** | Takes regular backups, recovers if system fails |
| **Optimization** | Changes file organization or indexes to improve speed |

**Example of DBA Tasks:**

```
Monday: A new employee joins → DBA creates login credentials
Tuesday: Employee leaves → DBA removes their access
Wednesday: System is running slow → DBA adds new indexes
Thursday: Hard disk fails → DBA restores from backup
```


***

## **Component 7️⃣: DATA FILES, INDICES, AND DATA DICTIONARY**

### **📁 Data Files**

- Contain the actual data stored in database
- Organized in specific ways for efficiency
- May be encrypted for security
- Not directly accessible to regular users (Protected!)

**Example:**

```
Student_Data.dat
├── Record 1: Roll_No=101, Name='Raj', Address='Mumbai'
├── Record 2: Roll_No=102, Name='Priya', Address='Delhi'
├── Record 3: Roll_No=103, Name='Amit', Address='Bangalore'
```


***

### **📑 Indices (Indexes)**

**What is an Index?** A special structure for FAST data retrieval

**How does it work?**
Like a **book's index** - instead of reading all 500 pages to find "Photosynthesis", you look in the index and jump directly to page 145!

**Example:**

Imagine Student table has 1 million records.

**WITHOUT Index:** Search for "Raj" → Read all 1 million records → Takes 10 seconds ❌

**WITH Index on Name:** Search for "Raj" → Use index → Jump directly → Takes 0.1 seconds ✅

**Types of Indexes:**

- **Primary Key Index:** On Roll_No (always fast)
- **Secondary Indexes:** On Name, Email, Phone (for quick searches)

```
Index Example:
    Name        →  Location in File
    'Raj'       →  Record 1
    'Priya'     →  Record 2
    'Amit'      →  Record 3
```


***

### **📖 Data Dictionary (System Catalog)** ⭐

**What is it?** A special database ABOUT your database (Metadata)

**What does it contain?**

```
DATA DICTIONARY Contents:
│
├─ Table Definitions
│  └─ Student: Roll_No, Name, Address, Age
│
├─ Column Information
│  └─ Age: Data type = INT, Range = 18-70, Required = YES
│
├─ Constraints
│  └─ Roll_No: UNIQUE, PRIMARY KEY
│
├─ Relationships
│  └─ Student enrolls in Course
│
├─ User Permissions
│  └─ Raj: Can READ Student table, WRITE to Marks table
│
├─ Indexes
│  └─ idx_rollno on Student.Roll_No
│
└─ Storage Information
   └─ Student table stored on Disk Sector 5000-6000
```

**Why is Data Dictionary important?**

It's like the **INSTRUCTION MANUAL** for the database. Every time the DBMS needs to:

- Execute a query → Check data dictionary for table structure
- Enforce constraints → Check data dictionary for rules
- Control access → Check data dictionary for permissions

**Real-World Analogy:**
Data Dictionary = **Office manual** that tells you everything about company policies, employee details, office procedures.

***

## **How All Components Work Together? (Step-by-Step Example)**

Let's trace a simple query through all components:

**Query:** `SELECT Name FROM Student WHERE Age > 20`

```
Step 1: User writes query
        ↓
Step 2: DML PRECOMPILER receives query
        ↓
Step 3: QUERY PROCESSOR
        - Parser checks syntax ✓
        - Queries DATA DICTIONARY for Student table structure ✓
        - Query Optimizer decides to use Age index ✓
        ↓
Step 4: DATABASE MANAGER
        - Authorization Control: Checks if user can read Student table ✓
        - Integrity Checker: Validates query is safe ✓
        - Command Processor: Converts to executable code ✓
        ↓
Step 5: FILE MANAGER
        - Locates Student_Data.dat file on disk ✓
        ↓
Step 6: Buffer Manager
        - Brings relevant data from disk to RAM ✓
        ↓
Step 7: Filter and execute
        - Retrieves all names where Age > 20 ✓
        ↓
Step 8: Return results to user
        ✓ Success!
```


***

## **Visual Summary: All Components**

```
┌────────────────────────────────────────────────────────────┐
│                    USER/APPLICATION                        │
│                   (Writes SQL Query)                       │
└──────────────────────┬─────────────────────────────────────┘
                       │
        ┌──────────────┴───────────────┐
        │                              │
   ┌────▼──────┐                  ┌────▼──────┐
   │DML        │                  │DDL        │
   │PRECOMPILER│                  │COMPILER   │
   └──────┬────┘                  └─────┬─────┘
          │                             │
          └─────────────┬───────────────┘
                        │
                  ┌─────▼────────┐
                  │ QUERY        │
                  │ PROCESSOR    │
                  └─────┬────────┘
                        │
          ┌─────────────┼──────────────┐
          │             │              │
    ┌─────▼────┐  ┌────▼───────┐  ┌────▼───────┐
    │DATABASE  │  │FILE        │  │ DATA       │
    │MANAGER   │  │MANAGER     │  │DICTIONARY  |
    └─────┬────┘  └─────┬──────┘  └────────────┘
          │             │
          └─────────────┼──────────────┐
                        │              │
                  ┌─────▼─────┐   ┌────▼─────┐
                  │DATA FILES │   │INDICES   │
                  │(on disk)  │   │(indexes) │
                  └───────────┘   └──────────┘
```


***

# **PART 6: DATABASE SYSTEM ARCHITECTURES**

Now that you understand what's INSIDE a DBMS, let's talk about how DBMS systems are DEPLOYED/ORGANIZED.

***

## **The Evolution of Database Architectures:**

### **Architecture 1: Centralized Database System (Very Old)**

```
┌──────────────────┐
│  Single Computer │
│  + Database      │
│  + All Users     │
└──────────────────┘

Problem: 
- If computer crashes, everyone loses access ❌
- Slow if many users access simultaneously ❌
- No scalability ❌
```

**Used in:** Very old mainframe systems

***

### **Architecture 2: Client-Server Architecture (Modern - MOST COMMON)** ⭐

**This is what you see today in most applications!**

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   CLIENT    │  │   CLIENT    │  │   CLIENT    │
│(User PC/App)│  │(Mobile App) │  │(Web Browser)│
└────────┬────┘  └────────┬────┘  └────────┬────┘
         │                │                │
         │   Network Connection (Internet) │
         │                │                │
         └────────────────┼────────────────┘
                          │
                  ┌───────▼────────┐
                  │   SERVER       │
                  │ (Powerful PC)  │
                  │ + DBMS         │
                  │ + Database     │
                  └────────────────┘
```

**Components:**

#### **FRONT-END (Client Side):**

- User's computer/mobile device
- Runs applications (WhatsApp, Instagram, Banking app)
- What users see and interact with
- Sends requests to server

**Examples of Front-End Interfaces:**

1. **Command Line Interface (CLI):** Type commands directly

```
SELECT * FROM Student WHERE Age > 20;
```

    - For expert DBA users
    - Very powerful but complex
2. **Graphical User Interface (GUI):** Click buttons, fill forms
    - For regular users
    - User-friendly, less powerful
3. **Web Interface:** Browser-based
    - Modern approach
    - Can access from anywhere

#### **BACK-END (Server Side):**

- Powerful computer (Database Server)
- Runs the DBMS software
- Stores and manages the database
- Processes all client requests
- Handles security, backups, recovery

**Example:**

```
Bank System:

CLIENT (Front-End)          SERVER (Back-End)
└─ Mobile App               ├─ DBMS Software
   ├─ Login screen          ├─ Account Database
   ├─ Check Balance button  ├─ Security system
   ├─ Transfer Money form   └─ Backup system

Customer taps "Transfer" → Request sent to Server → 
Server updates database → Server sends confirmation → 
App shows success message ✓
```


***

## **Advantages of Client-Server Architecture:**

| **Advantage** | **Explanation** |
| :-- | :-- |
| **Scalability** | Can add more clients without affecting server |
| **Performance** | Server is optimized for database operations |
| **Security** | Database is in one secure location |
| **Remote Access** | Users can access from anywhere via network |
| **Easy Maintenance** | Update server once, all clients benefit |
| **Cost Effective** | Cheap clients + expensive server = affordable |


***

## **Utilities in DBMS (Tools that help)**

### **1. Backup/Restore Utilities** 💾

**What:** Tools to save and recover database

**Why needed?** Accidents happen:

- Hard disk failure
- Power outage
- Virus attack
- Accidental data deletion

**How it works:**

```
BACKUP (Regular, like daily):
Day 1: Backup Database → Save to external drive
Day 2: Backup Database → Save to external drive
Day 3: Backup Database → Save to external drive

DISASTER on Day 4:
Hard disk crashes ❌

RECOVERY:
Use Day 3 backup → Restore database → Only 1 day of data lost ✓
```


***

### **2. Load/Unload Utilities** 📤📥

**What:** Tools to move data in/out of database

**Why needed?**

- Migrate data to new computer
- Upgrade DBMS version
- Transfer data between different systems

**How it works:**

```
UNLOAD:
Old Computer → Extract all data → Save to file

LOAD:
File → New Computer → Load all data → Start using

Example: Moving from Oracle to MySQL
```


***

### **3. Reporting/Analysis Utilities** 📊

**What:** Tools to analyze and visualize data

**Why needed?** Business decisions need data insights

**Examples:**

```
Management needs to know:
- How much revenue per month? → Generate graph
- Which product sells most? → Generate chart
- Which region has highest profit? → Generate report

Tools create visual reports for decision makers
```


***

# **PART 7: DATA MODELS AND TRENDS**

## **What is a Data Model?**

**Simple Definition:** A way to ORGANIZE and REPRESENT data in a database

**Think of it like:**

- **Architectural drawings** show different ways to build a house
- **Data models** show different ways to organize data

***

## **Why Do We Need Data Models?**

A good data model must:

1. **Define logical structure** → How are data items organized?
2. **Represent relationships** → How do different data items connect?
3. **Support constraints** → What rules apply to data?

***

## **The Main Data Models:**

### **1. CONCEPTUAL MODELS** (High-level, for planning)

#### **Entity-Relationship (ER) Model** ⭐ (Most Important!)

**What is it?** A model that shows entities, their attributes, and relationships

**Key Concepts:**

**Entity:** Something in the real world we want to store data about

```
Examples:
- Student (an entity)
- Course (an entity)
- Teacher (an entity)
```

**Attribute:** Properties of an entity

```
Student entity has attributes:
- Roll_No
- Name
- Address
- Email
```

**Relationship:** How entities are connected

```
Student ENROLLS IN Course
Teacher TEACHES Course
```

**Visual: ER Diagram (Entity-Relationship Diagram)**

```
┌──────────────┐          ┌─────────────────┐
│   STUDENT    │          │    COURSE       │
├──────────────┤          ├─────────────────┤
│ Roll_No (PK) │──ENROLLS─├ Course_Code (PK)│
│ Name         │  (M:N)   │ Name            │
│ Address      │◇─────────│ Credits         │
│ Email        │          └─────────────────┘
└──────────────┘          

M:N = Many Students can enroll in Many Courses
```

**Why ER Model is useful?**

- Easy to understand visually
- Great for database design
- Shows relationships clearly
- Used by all professional database designers

**Real Example from your college:**

```
ENTITIES:
1. Student (101 students)
2. Course (10 courses)
3. Faculty (20 teachers)

RELATIONSHIPS:
- Student ENROLLS-IN Course (one student takes multiple courses)
- Faculty TEACHES Course (one faculty teaches multiple courses)
- Student STUDIES-UNDER Faculty (one student has multiple faculty)

ATTRIBUTES:
Student: Roll_No, Name, DOB, Email, Phone
Course: Code, Title, Credits, Duration
Faculty: ID, Name, Department, Specialization
```


***

### **2. HIERARCHICAL MODEL** (Older, rarely used)

**What is it?** Data organized like a TREE structure (parent-child relationships)

**Structure:**

```
                        UNIVERSITY
                            │
        ┌───────────────────┼──────────────────────┐
        │                   │                      │
    Science              Commerce              Engineering
        │                   │                      │
    ┌───┴───┐           ┌───┴────┐          ┌──────┴─────┐
  Physics Chemistry   Biology Economics   Accounts      ECE
```

**Limitation:** Hard to represent many-to-many relationships

- A course taught by multiple faculty? Hard to show!
- A student taking courses from multiple faculty? Hard to show!

**Status:** ❌ Almost never used today (Outdated)

***

### **3. RECORD-BASED LOGICAL MODELS**

#### **Network Model**

**What is it?** Like Hierarchical but with flexible connections (not just tree)

**Structure:**

```
Student ◇────────────◇ Course
         ╲          ╱
          ╲        ╱
            Faculty
```

**Similar connections to hierarchical but more flexible**

**Limitation:** Complex programming, hard to maintain

**Status:** ❌ Rarely used (Mostly historical)

***

#### **Relational Model** ⭐⭐⭐ (MOST IMPORTANT TODAY!)

**What is it?** Data organized in TABLES (Rows and Columns)

**How it works:**

Everything is a TABLE!

```
TABLE: Student
┌──────────┬──────────┬────────────┐
│ Roll_No  │   Name   │  Address   │
├──────────┼──────────┼────────────┤
│   101    │   Raj    │  Mumbai    │
│   102    │   Priya  │  Delhi     │
│   103    │   Amit   │  Bangalore │
└──────────┴──────────┴────────────┘

TABLE: Course
┌─────────┬──────────────┬──────────┐
│ Code    │ Title        │ Credits  │
├─────────┼──────────────┼──────────┤
│ CS101   │ Programming  │   4      │
│ CS102   │ Database     │   3      │
│ CS103   │ Web Dev      │   3      │
└─────────┴──────────────┴──────────┘

TABLE: Enrollment
┌──────────┬──────────┐
│ Roll_No  │ Code     │
├──────────┼──────────┤
│   101    │ CS101    │
│   101    │ CS102    │
│   102    │ CS101    │
│   103    │ CS103    │
└──────────┴──────────┘
```

**Why Relational Model is best:**


| **Advantage** | **Explanation** |
| :-- | :-- |
| **Simple** | Easy tables to understand |
| **Flexible** | Can represent any relationship |
| **Powerful** | SQL query language is very powerful |
| **Reliable** | Proven for decades |
| **Maintainable** | Easy to modify structure |
| **Data Independence** | Can change storage without affecting programs |

**All major databases use this:**

- MySQL ✓
- PostgreSQL ✓
- Oracle ✓
- SQL Server ✓
- MongoDB (NoSQL variant) ✓

**Status:** ✅ Industry standard (Used everywhere!)

***

## **Modern Trends in Data Models:**

### **NoSQL Models** (New approach for specific needs)

**What is it?** Non-relational databases for flexible data

**Types:**

1. **Document Model** (MongoDB)
```json
{
  "Roll_No": 101,
  "Name": "Raj",
  "Address": "Mumbai",
  "Hobbies": ["Cricket", "Coding", "Gaming"],
  "GPA": 3.8
}
```

- Flexible structure
- Good for unstructured data

2. **Key-Value Model** (Redis)
```
Student:101 → {Name: Raj, Address: Mumbai}
Course:CS101 → {Title: Programming, Credits: 4}
```

- Very fast
- Simple

3. **Graph Model** (Neo4j)
```
Raj ──KNOWS── Priya ──KNOWS── Amit
└────WORKS_WITH────────────────┘
```

- Good for relationships
- Social networks

**When to use NoSQL:**

- Very large unstructured data (Big Data)
- Need extreme speed
- Flexible schema needed

**Status:** ✅ Growing but Relational still dominates

***

## **Comparison: All Data Models**

| **Model** | **Structure** | **Best For** | **Status** |
| :-- | :-- | :-- | :-- |
| **ER Model** | Conceptual (Diagrams) | Database Design | ✅ Always used |
| **Hierarchical** | Tree | Simple hierarchies | ❌ Outdated |
| **Network** | Graph | Complex relations | ❌ Rarely used |
| **Relational** | Tables | Most applications | ✅ Industry Standard |
| **NoSQL (Document)** | JSON-like | Flexible unstructured | ✅ Growing |
| **NoSQL (Graph)** | Nodes \& Links | Social networks | ✅ Growing |


***

## **Summary of Entire Unit 1:**

```
┌─────────────────────────────────────────────────────┐
│            UNIT 1 COMPLETE SUMMARY                  │
├─────────────────────────────────────────────────────┤
│                                                     │
│ WHAT: Database Management System                    │
│ WHY: Solves problems of File-Based systems          │
│ HOW: 3-Level Architecture                           │
│                                                     │
│ INSIDE DBMS:                                        │
│ ├─ DML Precompiler (Data Manipulation)              │
│ ├─ DDL Compiler (Data Definition)                   │
│ ├─ Query Processor (Optimize queries)               │
│ ├─ Database Manager (Controls everything)           │
│ ├─ File Manager (Physical files)                    │
│ └─ DBA (Person managing DBMS)                       │
│                                                     │
│ ARCHITECTURES:                                      │
│ ├─ Centralized (Old, one computer)                  │
│ └─ Client-Server (Modern, everywhere)               │
│                                                     │
│ DATA MODELS:                                        │
│ ├─ ER Model (Conceptual)                            │
│ ├─ Hierarchical (Outdated)                          │
│ ├─ Network (Outdated)                               │
│ ├─ Relational (Industry standard)                   │
│ └─ NoSQL (Modern, growing)                          │
│                                                     │
└─────────────────────────────────────────────────────┘
```


***

## **🎓 KEY TAKEAWAYS - Remember These:**

1. **Database vs DBMS:**
    - Database = organized data
    - DBMS = software managing that data
2. **Why 3-Level Architecture:**
    - Users see different views (External)
    - Designers define structure (Conceptual)
    - System handles storage (Physical)
3. **Main DBMS Components:**
    - DML/DDL to handle languages
    - Query Processor to optimize
    - Database Manager to control
    - DBA to manage everything
4. **Client-Server Today:**
    - Apps on your phone = Client
    - Company servers = Server
    - Network connects them
5. **Relational Model Rules:**
    - Data in tables
    - Used everywhere
    - Standard for DBMS

***

## **📚 FINAL CHECK YOUR PROGRESS:**

### **Questions to test your understanding:**

1. **What are 3 limitations of File-Based systems?**
2. **Name 5 advantages of Database approach**
3. **Explain the 3 levels of DBMS architecture**
4. **What is a mapping between levels? Why important?**
5. **Name 6 major components inside DBMS**
6. **What is the role of Database Administrator?**
7. **Difference between DML and DDL?**
8. **What is Data Dictionary?**
9. **How does Client-Server architecture work?**
10. **What is ER Model and why use it?**
11. **Compare Relational vs NoSQL models**
12. **What is an Index and why needed?**