# Paste this as a new cell at the END of your notebook and run it
import joblib, sklearn

joblib.dump({'lr': lr, 'scaler': scaler, 'feature_cols': feature_cols}, 'forex_model.pkl')

with open('requirements.txt', 'w') as f:
    f.write(f"streamlit\npandas=={pd.__version__}\nnumpy=={np.__version__}\n"
            f"scikit-learn=={sklearn.__version__}\njoblib=={joblib.__version__}\n")
