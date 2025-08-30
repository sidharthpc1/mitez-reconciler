from Mitez.reconciler import MitezReconciler

files = ["examples/dataa.csv", "examples/datab.csv"]

recon = MitezReconciler(files)
result, summary = recon.reconcile(strategy="review", threshold=0.8)

print("Reconciliation Results:")
print(result)

print("\nReport:")
print(summary)
