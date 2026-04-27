from src.workflow import run_training_workflow


def main() -> None:
    summary = run_training_workflow()

    print("\nHouse Price Prediction workflow completed successfully.")
    print(f"Rows used for training: {summary['dataset_rows']}")
    print(f"Best model: {summary['best_model']}")
    print(f"R2 score: {summary['best_metrics']['r2']:.4f}")
    print(f"MAE: {summary['best_metrics']['mae']:.2f}")
    print(f"RMSE: {summary['best_metrics']['rmse']:.2f}")
    print(f"Sample predicted price: INR {summary['sample_prediction']['predicted_price']:,.0f}")
    print("\nSaved outputs:")
    for path in summary["generated_files"]:
        print(f"- {path}")
    print("\nNext steps:")
    print("- Start the API with: uvicorn src.api:app --reload")
    print("- Start the dashboard from ./dashboard with: npm install && npm run dev")


if __name__ == "__main__":
    main()

