import pandas as pd

def calculate_demographic_data(print_data=True):
    #Read in the dataset
    df = pd.read_csv('adult.data.csv')
    #print(df.columns)

    #------------------------------------------------------------------------------
    #How many people of each race are represented in this dataset? This should be a Pandas series with race names as the index labels. (race column)
    race_count = df['race'].value_counts()

    #------------------------------------------------------------------------------
    #What is the average age of men?
    #average_age_men = int(df.loc[df['sex'] == 'Male', 'age'].mean())
    average_age_men = df.loc[df['sex'] == 'Male', 'age'].mean().round(1)#.astype(int)

    #------------------------------------------------------------------------------
    #What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = ((df['education'] == 'Bachelors').mean() * 100).round(1)#.astype(int)

    #------------------------------------------------------------------------------
    #What percentage of people with advanced education (Bachelors, Masters, or Doctorate) make more than 50K?
    #What percentage of people without advanced education make more than 50K?

    #Create starting dataframe of education and salary counts
    education_by_salary_df = pd.DataFrame(df.groupby(df['education'])['salary'].value_counts())
    #print(f'education_by_salary_df: {education_by_salary_df}')

    #Extract rows earning >50K from starting dataframe
    rich_list_df = education_by_salary_df.loc[(slice(None), '>50K'), :]
    #print(f'rich_list_df: {rich_list_df}')

    #Count all rows with higher eduction from starting dataframe
    higher_education_ct = education_by_salary_df.loc[['Bachelors', 'Masters', 'Doctorate']].sum()
    #print(f'higher_education_ct: {higher_education_ct}')

    #Remainder is lower education from starting dataframe
    lower_education_ct = education_by_salary_df.sum() - higher_education_ct
    #print(f'lower_education_ct: {lower_education_ct}')

    #Count rows with higher eduction from rich list
    high_ed_rich_list_ct = rich_list_df.loc[['Bachelors', 'Masters', 'Doctorate']].sum()
    #print(f'high_ed_rich_list_ct: {high_ed_rich_list_ct}')

    #Remainder is lower education from rich list
    lower_ed_rich_list_ct = rich_list_df.sum() - high_ed_rich_list_ct
    #print(f'lower_ed_rich_list_ct: {lower_ed_rich_list_ct}')

    # create percentage from counts
    higher_education_rich = (high_ed_rich_list_ct / higher_education_ct * 100).round(1)
    lower_education_rich = (lower_ed_rich_list_ct / lower_education_ct * 100).round(1)

    #------------------------------------------------------------------------------
    #What is the minimum number of hours a person works per week?
    min_work_hours = df['hours-per-week'].min().round(1)

    #------------------------------------------------------------------------------
    #What percentage of the people who work the minimum number of hours per week have a salary of more than 50K?
    #Create starting dataframe of work hours and salary counts
    hours_by_salary_df = pd.DataFrame(df.groupby(df['hours-per-week'])['salary'].value_counts())
    #print(f'hours_by_salary_df: {hours_by_salary_df}')

    #Count all rows working min hours from starting dataframe
    min_df = hours_by_salary_df.loc[min_work_hours, :]
    min_ct = min_df.sum()
    #print(f'min_ct: {min_ct}')

    #Count all rows earning >50K from min hours dataframe
    min_rich_ct = min_df.loc['>50K'].sum()
    #print(f'min_rich_ct: {min_rich_ct}')

    rich_percentage = (min_rich_ct / min_ct * 100).round(1)

    #------------------------------------------------------------------------------
    #What country has the highest percentage of people that earn >50K and what is that percentage?

    #Create dataframe of # of rich people by country
    rich_country_df = df[df['salary'] == '>50K'].groupby('native-country')['native-country'].value_counts()
    #print(f'rich_country_df: {rich_country_df}')

    #Create dataframe of total # of people by country
    total_country_df = df.groupby('native-country')['native-country'].count()
    #print(f'total_country_df: {total_country_df}')

    #Create dataframe of percentage of rich people by country
    percent_df = rich_country_df*100/total_country_df
    print(f'percent_df: {percent_df}')

    # returns the country name
    highest_earning_country = percent_df.idxmax()
    # returns the percentage value
    highest_earning_country_percentage = percent_df.max().round(1)

    #------------------------------------------------------------------------------
    #Identify the most popular occupation for those who earn >50K in India.
    #Create data file of indian people who are rich
    rich_indian_jobs_df = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    print(f'rich_indian_jobs_df: {rich_indian_jobs_df}')

    top_IN_occupation = rich_indian_jobs_df['occupation'].value_counts().idxmax()
    print(f'top_IN_occupation: {top_IN_occupation}')

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
