import os
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

DB_PATH = "hanover.db"
OUTPUT_DIR = "/workspaces/DW-workspace-RodriguezWilliam"  # adjust if needed

def temp_range_label(temp):
    if pd.isna(temp):
        return 'Unknown'
    elif temp < 40:
        return '30-40F'
    elif temp < 50:
        return '40-50F'
    elif temp < 60:
        return '50-60F'
    elif temp < 70:
        return '60-70F'
    else:
        return '70F+'

def simplify_condition(cond):
    if pd.isna(cond):
        return 'Unknown'
    cond = cond.lower()
    if 'rain' in cond:
        return 'Rain'
    elif 'cloud' in cond or 'overcast' in cond:
        return 'Cloudy'
    elif 'sun' in cond or 'clear' in cond:
        return 'Sunny'
    else:
        return cond.title()

def main():
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql("SELECT * FROM games_schedule", conn)

    # 🔎 Debug info
    print("Data loaded:", df.shape)
    print("Columns:", df.columns.tolist())
    print(df.head())

    if df.empty:
        print("❌ No data in games_schedule — cannot make plots.")
        return

    # Add calculated columns
    df['win'] = df['result'].str.strip().str.startswith('W')
    df['temp_range'] = df['avgtemp_f'].apply(temp_range_label)
    df['simple_condition'] = df['condition'].apply(simplify_condition)

    # --- Summarize by temperature ---
    temp_summary = df.groupby('temp_range')['win'].agg(['count', 'sum'])
    temp_summary['losses'] = temp_summary['count'] - temp_summary['sum']
    temp_summary.rename(columns={'sum': 'wins'}, inplace=True)
    temp_summary['win_pct'] = (temp_summary['wins'] / temp_summary['count']).round(3)
    print("\nWin/Loss record by temperature range:")
    print(temp_summary)

    # --- Summarize by condition ---
    condition_summary = df.groupby('simple_condition')['win'].agg(['count', 'sum'])
    condition_summary['losses'] = condition_summary['count'] - condition_summary['sum']
    condition_summary.rename(columns={'sum': 'wins'}, inplace=True)
    condition_summary['win_pct'] = (condition_summary['wins'] / condition_summary['count']).round(3)
    print("\nWin/Loss record by weather condition:")
    print(condition_summary)

    # --- Plot 1: Temperature Win/Loss ---
    fig, ax = plt.subplots(figsize=(9, 5))
    ordered_ranges = ['30-40F', '40-50F', '50-60F', '60-70F', '70F+', 'Unknown']
    temp_summary = temp_summary.reindex(ordered_ranges)
    temp_summary[['wins', 'losses']] = temp_summary[['wins', 'losses']].fillna(0)

    temp_summary[['wins', 'losses']].plot(
        kind='bar',
        stacked=True,
        ax=ax,
        color=['green', 'red']
    )
    ax.set_title('Hanover Win/Loss Record by Temperature Range')
    ax.set_ylabel('Number of Games')
    ax.set_xlabel('Temperature Range')

    for i, (wins, losses) in enumerate(zip(temp_summary['wins'], temp_summary['losses'])):
        if wins > 0:
            ax.text(i, wins / 2, f'{int(wins)}W', ha='center', color='white', fontweight='bold')
        if losses > 0:
            ax.text(i, wins + (losses / 2), f'{int(losses)}L', ha='center', color='black', fontweight='bold')

    plt.tight_layout()
    path1 = os.path.join(OUTPUT_DIR, "temp_range_win_loss.png")
    plt.savefig(path1)
    plt.close(fig)
    print(f"✅ Saved {path1}")

    # --- Plot 2: Win % by Condition ---
    fig, ax = plt.subplots(figsize=(8, 5))
    condition_summary.sort_values(by='win_pct', ascending=False, inplace=True)
    bars = ax.bar(condition_summary.index, condition_summary['win_pct'], color='skyblue')
    ax.set_title('Hanover Win Percentage by Weather Condition')
    ax.set_ylabel('Win Percentage')
    ax.set_ylim(0, 1)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.3f}', xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')

    plt.tight_layout()
    path2 = os.path.join(OUTPUT_DIR, "condition_win_pct.png")
    plt.savefig(path2)
    plt.close(fig)
    print(f"✅ Saved {path2}")

if __name__ == "__main__":
    main()

