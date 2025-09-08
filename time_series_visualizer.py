import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates = ['date'], index_col = ['date'])

# Clean data
#ana's comment: filtering out both 2,5% extremes
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975)) 
]


def draw_line_plot():
    # Draw line plot
    #ana's comment: creating the fig and the ax to receive the lin graph
    fig, ax = plt.subplots(figsize = (14, 6))

    #ana's comment: actually creating the graph where x-axis = dates and y-axis = values of the vizualizations 
    ax.plot(df.index, df['value'])
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019') #ana's comment: attributing a title
    ax.set_xlabel('Date') #ana's comment: attributing a x title
    ax.set_ylabel('Page Views') #ana's comment: attributing a y title


    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig
draw_line_plot()

def draw_bar_plot():
    #ana's comment: create columns 'year' and 'month' from the date (df index)
    df_copy = df.copy() #ana's comment: creating a copy of the df
    df_copy['year'] = df_copy.index.year
    df_copy['month'] = df_copy.index.month
    
    #ana's comment: group the rows based on year and month and calculate the mean of the columns value
    #ana's comment: unstack function helps the months in columns instead of index
    df_bar = df_copy.groupby(['year', 'month'])['value'].mean().unstack()

    #ana's comment: here, I created a list giving names to the months instead of numbers (1-12)
    df_bar.columns = ['January', 'February', 'March', 'April', 'May', 'June', 
    'July', 'August', 'September', 'October', 'November', 'December']

    # Draw bar plot
    #ana's comment: creating the fig and the ax to receive the bar graph
    fig, ax = plt.subplots(figsize = (12, 12))

    #ana's comment: using plot to create a bar graph
    df_bar.plot(kind='bar', ax=ax)
    
    ax.set_xlabel('Years') #ana's comment: attributing a x title
    ax.set_ylabel('Average Page Views') #ana's comment: attributing a y title
    ax.legend(title='Months') #ana's comment: attributing a legend

   
    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig
draw_bar_plot()

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    #ana's comment: creating one fig and two ax's to receive both box plots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    #ana's comment: creating the box plot with seaborn
    sns.boxplot(x='year', y='value', data=df_box, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)') #ana's comment: attributing a title
    ax1.set_xlabel('Year') #ana's comment: attributing a x title
    ax1.set_ylabel('Page Views') #ana's comment: attributing a y title

    #ana's comment: creating the second box plot with seaborn
    #ana's comment: attributing an order for the months
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(x='month', y='value', data=df_box, order=month_order, ax=ax2)
    ax2.set_title('Month-wise Box Plot (Seasonality)') #ana's comment: attributing a title
    ax2.set_xlabel('Month') #ana's comment: attributing x a  title
    ax2.set_ylabel('Page Views') #ana's comment: attributing y a title


    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
draw_box_plot()