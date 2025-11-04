import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load your pre-built data tables
customer_demographics = pd.read_csv('customer_demographics.csv')
account_card_activity = pd.read_csv('account_card_activity.csv')
top_recommendations = pd.read_csv('top_recommendations.csv')  # Save this as a CSV from your notebook
all_preds = pd.read_csv('all_preds.csv')  # Created with your all-offers prediction loop

# Sidebar for user selection
st.sidebar.title("NBA Recommendation Explorer")

customer_id = st.sidebar.selectbox(
    "Select a Customer:",
    top_recommendations['CustomerID'].unique()
)

# Show Recommendation
rec = top_recommendations[top_recommendations['CustomerID'] == customer_id].iloc[0]
st.write(f"## Recommendation for Customer {customer_id}")
st.write(f"**Offer:** {rec['CampaignType']} ({rec['OfferID']})")
st.write(f"**Predicted Acceptance Probability:** {rec['Acceptance_Prob']:.2f}")
st.write(f"**Rationale:** {rec['Rationale']}")

# Extra charts - Customer-specific predicted probabilities for all offers
st.write("---")
st.write("### Acceptance Probabilities for All Offers (Personalized)")

offers_for_customer = all_preds[all_preds['CustomerID'] == customer_id].sort_values("Acceptance_Prob", ascending=False)

fig, ax = plt.subplots(figsize=(8, 4))
offers_for_customer.plot(
    x='CampaignType',
    y='Acceptance_Prob',
    kind='bar',
    color='mediumpurple',
    ax=ax,
    legend=False
)
ax.set_ylabel('Predicted Acceptance Probability')
ax.set_title('Offer-by-Offer Probabilities for Selected Customer')
ax.set_ylim(0, 1)
plt.xticks(rotation=0)
st.pyplot(fig)

st.write("---")
st.write("View and interact with all customer recommendations in the table below:")
st.dataframe(top_recommendations)
