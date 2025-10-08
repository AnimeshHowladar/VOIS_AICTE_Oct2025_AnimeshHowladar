import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
file_path = r"C:\Users\anime\Downloads\1730285881-Airbnb_Open_Data.xlsx"
df = pd.read_excel(file_path)

# Basic cleaning
df.dropna(subset=['neighbourhood group', 'price'], inplace=True)
df.fillna({'Construction year': 0, 'review rate number': 0, 'service fee': 0}, inplace=True)

# --- 1️⃣ Property Types ---
print("\n1️⃣ Property Types in Dataset:")
print(df['room type'].value_counts())

# --- 2️⃣ Neighborhood with Highest Number of Listings ---
print("\n2️⃣ Neighborhood Group with Highest Listings:")
print(df['neighbourhood group'].value_counts())

# --- 3️⃣ Neighborhoods with Highest Average Price ---
print("\n3️⃣ Highest Average Airbnb Price by Neighborhood Group:")
print(df.groupby('neighbourhood group')['price'].mean().sort_values(ascending=False))

# --- 4️⃣ Relationship between Construction Year and Price ---
print("\n4️⃣ Correlation between Construction Year and Price:")
corr_year_price = df['Construction year'].corr(df['price'])
print(f"Correlation: {corr_year_price:.3f}")

sns.scatterplot(x='Construction year', y='price', data=df, alpha=0.3)
plt.title('Relationship Between Construction Year and Price')
plt.show()

# --- 5️⃣ Top 10 Hosts by Listing Count ---
print("\n5️⃣ Top 10 Hosts by Listing Count:")
top_hosts = df.groupby(['host id', 'host name'])['calculated host listings count'].sum().nlargest(10)
print(top_hosts)

# --- 6️⃣ Verified Hosts and Positive Reviews ---
print("\n6️⃣ Average Review Rating by Host Verification:")
print(df.groupby('host_identity_verified')['review rate number'].mean())

# --- 7️⃣ Correlation between Price and Service Fee ---
print("\n7️⃣ Correlation Between Price and Service Fee:")
corr_price_fee = df['price'].corr(df['service fee'])
print(f"Correlation: {corr_price_fee:.3f}")

sns.scatterplot(x='service fee', y='price', data=df, alpha=0.3)
plt.title('Price vs Service Fee')
plt.show()

# --- 8️⃣ Average Review Rating by Neighborhood and Room Type ---
print("\n8️⃣ Average Review Rating by Neighborhood Group and Room Type:")
avg_review = df.groupby(['neighbourhood group', 'room type'])['review rate number'].mean().unstack()
print(avg_review)

# --- 9️⃣ Host Listing Count vs Availability ---
print("\n9️⃣ Correlation Between Host Listing Count and Availability:")
corr_listings_avail = df['calculated host listings count'].corr(df['availability 365'])
print(f"Correlation: {corr_listings_avail:.3f}")

sns.scatterplot(x='calculated host listings count', y='availability 365', data=df, alpha=0.3)
plt.title('Host Listing Count vs Availability')
plt.show()
