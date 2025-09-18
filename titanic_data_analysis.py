import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Loading the cleaned data set
df = pd.read_csv('data/titanic_cleaned.csv')
print(df.head())   #first five rows of the csv file to get an idea

""" STUDYING THE DATA """

# --- Overall survival rate in percentage ---
def overall_survival(df):
    print('survival percentage ',df['survived'].mean()*100)

# --- Survival percentage by gender ---
def survival_percentage_gender(df):
    print("Survival rate by gender in %:")
    print(df.groupby('sex')['survived'].mean()*100)

# --- Survival by class ---
def survival_percentge_class(df):
    print("Survival rate by class in %:")
    print(df.groupby('class')['survived'].mean()*100)


# --- TIME FOR DATA VISUALIZATION WITH THE HELP OF THE GRAPHS/CHARTS/PLOTS---

def Survival_chart(df):
    survival_counts = df['survived'].value_counts()

    # Creating a figure with 1 row, 2 columns
    # As in subplots we assume the canvas as a matrix
    fig, axes = plt.subplots(1, 2, figsize=(12,5))

    # --- Bar Plot of survivor vs non-survivor ---
    # axes[0] as it indicates the first column of our subplot
    axes[0].bar(survival_counts.index, survival_counts.values, color=['red','green'])
    axes[0].set_xticks([0,1])
    axes[0].set_xticklabels(['Did Not Survive','Survived'])
    axes[0].set_ylabel('Number of Passengers')
    axes[0].set_title('Overall Survival Count')

    # --- Pie Chart of survivor vs non survivor ---
    # axes[1] as it indicates the second column of our subplot
    axes[1].pie(survival_counts.values, labels=['Did Not Survive','Survived'], 
                autopct='%1.1f%%', colors=['red','green'])
    axes[1].set_title('Overall Survival Percentage')
    plt.tight_layout()
    plt.show()

# Survival count/percentage with respect to gender
def Survival_by_gender(df):
    survival_counts = df['survived'].value_counts()
    fig,axes = plt.subplots(1,2,figsize=(12,5))


    # plot of the counts 
    sns.countplot(x='sex',hue='survived',data=df,ax=axes[0],palette=['red','green'])
    axes[0].set_title('Survial count with respect to the gender')
    axes[0].set_ylabel('number of the people on the ship')


    # percentage division of genders 
    gender_pct = df.groupby('sex')['survived'].mean()*100
    axes[1].bar(gender_pct.index,gender_pct.values,color=['blue','orange'])
    axes[1].set_title('Survival Percentage by Gender')
    axes[1].set_ylabel('Survival Rate (%)')

    plt.tight_layout()
    plt.show()

# Survival count/percentage with respect to the class
def Survival_by_class(df):
    survival_counts = df['survived'].value_counts()
    fig,axes = plt.subplots(1,2,figsize=(12,5))


    # plot of the counts 
    sns.countplot(x='pclass',hue='survived',data=df,ax=axes[0],palette=['red','green'])
    axes[0].set_title('Survial count with respect to the Class')
    axes[0].set_ylabel('number of the people on the ship')


    # percentage division of class 
    class_pct = df.groupby('pclass')['survived'].mean()*100
    axes[1].bar(class_pct.index,class_pct.values,color=['blue','orange','yellow'])
    axes[1].set_title('Survival Percentage by class')
    axes[1].set_ylabel('Survival Rate (%)')

    plt.tight_layout()
    plt.show()


def age_distribution(df):
    fig, axes = plt.subplots(1, 2, figsize=(14,5))

    # Histogram
    sns.histplot(data=df, x='age', hue='survived', multiple='stack', bins=30, ax=axes[0], palette=['red','green'])
    axes[0].set_title('Age Distribution by Survival')
    axes[0].set_xlabel('Age')
    axes[0].set_ylabel('Number of Passengers')

    # KDE Plot
    sns.kdeplot(data=df[df['survived']==0]['age'], ax=axes[1], color='red', fill=True, label='Did Not Survive')
    sns.kdeplot(data=df[df['survived']==1]['age'], ax=axes[1], color='green', fill=True, label='Survived')
    axes[1].set_title('Age Distribution (KDE) by Survival')
    axes[1].set_xlabel('Age')
    axes[1].set_ylabel('Density')
    axes[1].legend()

    plt.tight_layout()
    plt.show()


def fare_survival(df):
    fig, axes = plt.subplots(1, 2, figsize=(14,5))

    # Boxplot
    sns.boxplot(x='survived', y='fare', data=df, ax=axes[0], palette=['red','green'])
    axes[0].set_title('Fare Distribution by Survival (Boxplot)')
    axes[0].set_xlabel('Survived')
    axes[0].set_ylabel('Fare')

    # Violin plot
    sns.violinplot(x='survived', y='fare', data=df, ax=axes[1], palette=['red','green'])
    axes[1].set_title('Fare Distribution by Survival (Violin)')
    axes[1].set_xlabel('Survived')
    axes[1].set_ylabel('Fare')

    plt.tight_layout()
    plt.show()


#--- making a selection what to see from the data ---
def main():
    while True:
        print('\nTitanic data of survivors and non-survivors')
        print('1. Overall Survivor percentage')
        print('2. Survivor percentage with respect to the gender')
        print('3. Survivor percentage with respect to the Class 1,2 and 3')
        print('4. The Bar chart and the pie of survivor vs non-survivor ')
        print('5. The hue bar plot and the bar comparison '
              'between survivors and non survivor according to the gender')
        print('6. The hue bar plot and the bar comparison '
              'between survivors and non survivor according to the class')
        print('7. Histogram and the KDE plot with respect to the age of survivor')
        print('8. The box plot and the violin plot according to the fare paid by the survivor and non-survivor')
        print('9. EXIT')

        try:
            choice = int(input('Enter the data or graph you want to see: '))
        except ValueError:
            print("Please enter a valid number (1–9).")
            continue

        if choice == 1:
            overall_survival(df)
        elif choice == 2:
            survival_percentage_gender(df)
        elif choice == 3:
            survival_percentge_class(df)
        elif choice == 4:
            Survival_chart(df)
        elif choice == 5:
            Survival_by_gender(df)
        elif choice == 6:
            Survival_by_class(df)
        elif choice == 7:
            age_distribution(df)
        elif choice == 8:
            fare_survival(df)
        elif choice == 9:
            print('Exiting the program')
            break
        else:
            print('Invalid choice, enter number from range 1 to 9.')

if __name__ == "__main__":
    main()
