from config.settings import ALPHABET
from learner.lstar import LStarMealy
from algorithms.minimization import minimize_mealy
from evaluation.f1_score import evaluate_f1
from model_to_grammar import print_grammar




if __name__=="__main__":

    print("[!] Starting Real-World L* Learning on Port 21...")

    learner=LStarMealy(ALPHABET)

    model=learner.run()

    model.export_dot("Before_new.dot")

    print("Before minimisation- states:",len(model.transitions))

    #Dataset creation

    rpni_dataset = learner.get_rpni_dataset()

    print(f"Dataset size: {len(rpni_dataset)}")
    print("\nSample entries:")

    for sample in rpni_dataset[:10]:
        print(sample)
    
    with open("rpni_dataset.txt", "w") as f:
        for item in rpni_dataset:
            f.write(str(item) + "\n")

    print(f"Saved {len(rpni_dataset)} entries to rpni_dataset.txt")

    min_model=minimize_mealy(model,ALPHABET)

    print("Minimized states:",len(min_model.transitions))

    min_model.export_dot("After_min_last.dot")
    

    print("Sample mq_cache entries:\n")

    for seq, outputs in list(learner.mq_cache.items())[:-20]:
        print(seq, "->", outputs)
    #print_grammar(model)

    learner.analyze_queries()

    precision,recall,f1=evaluate_f1(min_model,ALPHABET)

    print("Precision",precision)
    print("Recall",recall)
    print("F1 Score",f1)

    print("[+] Done!")
