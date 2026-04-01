def fiftythirtytwenty(ati):
  return{
    "Needs": round(ati * 0.50, 2),
    "Wants": round(ati * 0.30, 2),
    "Savings": round(ati * 0.20, 2)
  }
print(fiftythirtytwenty(50000))