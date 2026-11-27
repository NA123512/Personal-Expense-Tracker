/*
 * ============================================================================
 * Project Title : Personal Expense Tracker
 * Course        : CSE 1st Semester (Structured Programming / C Language)
 * Concepts Used : Structures, Array of Structures, Loops, Switch-case,
 *                 Functions, Basic File Handling (I/O).
 * ============================================================================
 */

#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_EXPENSES 100
#define FILE_NAME "expenses.txt"

// ----------------------------------------------------------------------------
// 1. DATA STRUCTURE DEFINITION
// ----------------------------------------------------------------------------
struct Expense {
    char date[15];       // Date formatted as DD-MM-YYYY (e.g., 26-11-2026)
    char category[20];   // Category: Food, Transport, Study, Others
    float amount;        // Expense amount in currency
    char note[50];       // Short note/description
};

// ----------------------------------------------------------------------------
// FUNCTION DECLARATIONS (PROTOTYPES)
// ----------------------------------------------------------------------------
int loadExpenses(struct Expense list[]);
void saveExpenses(struct Expense list[], int count);
float calculateTotal(struct Expense list[], int count);
void checkBudgetAlert(float totalSpent, float budget);
int addExpense(struct Expense list[], int count, float budget);
void viewAllExpenses(struct Expense list[], int count);
void showCategorySummaryAndHighest(struct Expense list[], int count);

// ----------------------------------------------------------------------------
// MAIN FUNCTION: Controls program flow with while-loop & switch-case
// ----------------------------------------------------------------------------
int main() {
    struct Expense list[MAX_EXPENSES];
    int count = 0;          // Tracks how many expenses are currently stored
    float budget = 0.0;     // Total budget set by the user
    int choice = 0;

    printf("============================================================\n");
    printf("         WELCOME TO PERSONAL EXPENSE TRACKER                \n");
    printf("============================================================\n");

    // Step 1: Automatically load saved expenses from file on startup
    count = loadExpenses(list);
    if (count > 0) {
        printf("[Info] Successfully loaded %d existing expense(s) from '%s'.\n", count, FILE_NAME);
    } else {
        printf("[Info] No previous records found. Starting fresh!\n");
    }

    // Step 2: Budget Setup at start
    printf("\nPlease set your total budget for this period: ");
    while (scanf("%f", &budget) != 1 || budget <= 0) {
        printf("Invalid input! Please enter a valid positive number for budget: ");
        while (getchar() != '\n'); // Clear keyboard buffer
    }

    // Show initial budget status
    float initialTotal = calculateTotal(list, count);
    checkBudgetAlert(initialTotal, budget);

    // Step 3: Main Menu Loop
    while (1) {
        printf("\n==================== MAIN MENU ====================\n");
        printf("1. Add Expense\n");
        printf("2. View All Expenses\n");
        printf("3. Category-wise Summary & Highest Expense\n");
        printf("4. Budget Alert Check\n");
        printf("5. Exit\n");
        printf("===================================================\n");
        printf("Enter your choice (1-5): ");

        if (scanf("%d", &choice) != 1) {
            printf("\n[Error] Please enter numbers only (1-5).\n");
            while (getchar() != '\n'); // Clear invalid characters from buffer
            continue;
        }

        switch (choice) {
            case 1:
                count = addExpense(list, count, budget);
                break;

            case 2:
                viewAllExpenses(list, count);
                break;

            case 3:
                showCategorySummaryAndHighest(list, count);
                break;

            case 4: {
                float totalSpent = calculateTotal(list, count);
                checkBudgetAlert(totalSpent, budget);
                break;
            }

            case 5:
                printf("\nSaving your data to '%s'...\n", FILE_NAME);
                saveExpenses(list, count);
                printf("All data saved successfully!\n");
                printf("Thank you for using Personal Expense Tracker. Goodbye!\n");
                return 0; // Terminate program cleanly

            default:
                printf("\n[Error] Invalid option! Please choose between 1 and 5.\n");
                break;
        }
    }

    return 0;
}

// ----------------------------------------------------------------------------
// 2. FILE HANDLING: Load expenses from file
// ----------------------------------------------------------------------------
int loadExpenses(struct Expense list[]) {
    FILE *fp = fopen(FILE_NAME, "r");
    if (fp == NULL) {
        // If file doesn't exist yet, it's fine (first run)
        return 0;
    }

    int count = 0;
    // Read formatted data line-by-line until EOF or MAX_EXPENSES reached
    while (count < MAX_EXPENSES && 
           fscanf(fp, "%14s %19s %f %[^\n]", list[count].date, list[count].category, 
                  &list[count].amount, list[count].note) == 4) {
        
        // Remove trailing carriage return '\r' if running on Windows
        int len = strlen(list[count].note);
        if (len > 0 && list[count].note[len - 1] == '\r') {
            list[count].note[len - 1] = '\0';
        }
        count++;
    }

    fclose(fp);
    return count;
}

// ----------------------------------------------------------------------------
// 3. FILE HANDLING: Save expenses to file
// ----------------------------------------------------------------------------
void saveExpenses(struct Expense list[], int count) {
    FILE *fp = fopen(FILE_NAME, "w");
    if (fp == NULL) {
        printf("\n[Error] Could not open file for writing!\n");
        return;
    }

    for (int i = 0; i < count; i++) {
        fprintf(fp, "%s %s %.2f %s\n", list[i].date, list[i].category, 
                list[i].amount, list[i].note);
    }

    fclose(fp);
}

// ----------------------------------------------------------------------------
// 4. HELPER: Calculate grand total spending
// ----------------------------------------------------------------------------
float calculateTotal(struct Expense list[], int count) {
    float total = 0.0;
    for (int i = 0; i < count; i++) {
        total += list[i].amount;
    }
    return total;
}

// ----------------------------------------------------------------------------
// 5. BUDGET ALERT: Warning at >= 80%, Danger at > 100%
// ----------------------------------------------------------------------------
void checkBudgetAlert(float totalSpent, float budget) {
    float percentage = 0.0;
    if (budget > 0) {
        percentage = (totalSpent / budget) * 100.0;
    }

    printf("\n---------------- BUDGET STATUS ----------------\n");
    printf("Total Budget   : %.2f\n", budget);
    printf("Total Spent    : %.2f\n", totalSpent);
    printf("Budget Used    : %.1f%%\n", percentage);

    if (totalSpent > budget) {
        printf("\n>>> [DANGER ALERT] Over budget by %.2f! <<<\n", totalSpent - budget);
        printf("You have exceeded 100%% of your budget. Stop extra spending!\n");
    } else if (percentage >= 80.0) {
        printf("\n>>> [WARNING ALERT] Approaching budget limit! <<<\n", percentage);
        printf("You have consumed %.1f%% of your budget. Remaining: %.2f\n", percentage, budget - totalSpent);
    } else {
        printf("\n[STATUS: SAFE] You are well within your budget. Remaining: %.2f\n", budget - totalSpent);
    }
    printf("-----------------------------------------------\n");
}

// ----------------------------------------------------------------------------
// 6. ADD EXPENSE
// ----------------------------------------------------------------------------
int addExpense(struct Expense list[], int count, float budget) {
    if (count >= MAX_EXPENSES) {
        printf("\n[Error] Memory full! Cannot store more than %d expenses.\n", MAX_EXPENSES);
        return count;
    }

    printf("\n--- ADD NEW EXPENSE ---\n");

    // 1. Enter Date
    printf("Enter Date (DD-MM-YYYY): ");
    scanf("%14s", list[count].date);

    // 2. Select Category via easy numerical menu (prevents typos)
    int catChoice = 0;
    printf("\nSelect Category:\n");
    printf("  1. Food\n");
    printf("  2. Transport\n");
    printf("  3. Study\n");
    printf("  4. Others\n");
    printf("Enter category choice (1-4): ");
    while (scanf("%d", &catChoice) != 1 || catChoice < 1 || catChoice > 4) {
        printf("Invalid choice! Please select 1, 2, 3, or 4: ");
        while (getchar() != '\n'); // Clear buffer
    }

    switch (catChoice) {
        case 1: strcpy(list[count].category, "Food"); break;
        case 2: strcpy(list[count].category, "Transport"); break;
        case 3: strcpy(list[count].category, "Study"); break;
        case 4: strcpy(list[count].category, "Others"); break;
    }

    // 3. Enter Amount
    printf("Enter Amount: ");
    while (scanf("%f", &list[count].amount) != 1 || list[count].amount <= 0) {
        printf("Invalid amount! Please enter a positive number: ");
        while (getchar() != '\n'); // Clear buffer
    }

    // 4. Enter Note (using " %[^\n]" to read multi-word string with spaces)
    printf("Enter Short Note / Description: ");
    scanf(" %[^\n]", list[count].note);

    count++;

    // Auto-save to file immediately so work is never lost
    saveExpenses(list, count);
    printf("\n[Success] Expense added and saved successfully!\n");

    // Immediately trigger budget check after adding expense
    float totalSpent = calculateTotal(list, count);
    checkBudgetAlert(totalSpent, budget);

    return count;
}

// ----------------------------------------------------------------------------
// 7. VIEW ALL EXPENSES
// ----------------------------------------------------------------------------
void viewAllExpenses(struct Expense list[], int count) {
    if (count == 0) {
        printf("\n[Info] No expenses recorded yet. Choose Option 1 to add some!\n");
        return;
    }

    printf("\n============================= ALL EXPENSES =============================\n");
    // Formatted table columns: %-4s means left-aligned with width 4
    printf("%-4s | %-12s | %-12s | %-10s | %-25s\n", "No.", "Date", "Category", "Amount", "Note");
    printf("------------------------------------------------------------------------\n");

    float total = 0.0;
    for (int i = 0; i < count; i++) {
        printf("%-4d | %-12s | %-12s | %-10.2f | %-25s\n", 
               i + 1, list[i].date, list[i].category, list[i].amount, list[i].note);
        total += list[i].amount;
    }

    printf("------------------------------------------------------------------------\n");
    printf("Grand Total Spending: %.2f\n", total);
    printf("========================================================================\n");
}

// ----------------------------------------------------------------------------
// 8. CATEGORY-WISE SUMMARY & HIGHEST EXPENSE
// ----------------------------------------------------------------------------
void showCategorySummaryAndHighest(struct Expense list[], int count) {
    if (count == 0) {
        printf("\n[Info] No expenses recorded yet.\n");
        return;
    }

    float foodTotal = 0.0;
    float transportTotal = 0.0;
    float studyTotal = 0.0;
    float othersTotal = 0.0;
    int highestIndex = 0;

    for (int i = 0; i < count; i++) {
        // Categorize using string comparison
        if (strcmp(list[i].category, "Food") == 0) {
            foodTotal += list[i].amount;
        } else if (strcmp(list[i].category, "Transport") == 0) {
            transportTotal += list[i].amount;
        } else if (strcmp(list[i].category, "Study") == 0) {
            studyTotal += list[i].amount;
        } else {
            othersTotal += list[i].amount;
        }

        // Check for highest expense
        if (list[i].amount > list[highestIndex].amount) {
            highestIndex = i;
        }
    }

    float grandTotal = foodTotal + transportTotal + studyTotal + othersTotal;

    printf("\n================ CATEGORY-WISE SUMMARY ================\n");
    printf("%-15s : %.2f\n", "1. Food", foodTotal);
    printf("%-15s : %.2f\n", "2. Transport", transportTotal);
    printf("%-15s : %.2f\n", "3. Study", studyTotal);
    printf("%-15s : %.2f\n", "4. Others", othersTotal);
    printf("-------------------------------------------------------\n");
    printf("%-15s : %.2f\n", "Grand Total", grandTotal);
    printf("=======================================================\n");

    printf("\n=================== HIGHEST EXPENSE ===================\n");
    printf("Date     : %s\n", list[highestIndex].date);
    printf("Category : %s\n", list[highestIndex].category);
    printf("Amount   : %.2f\n", list[highestIndex].amount);
    printf("Note     : %s\n", list[highestIndex].note);
    printf("=======================================================\n");
}
