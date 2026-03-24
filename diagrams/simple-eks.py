# simple-eks.py
from diagrams import Cluster, Diagram
from diagrams.aws.network import ELB, Route53
from diagrams.aws.storage import EFS
from diagrams.k8s.network import Ingress, Service
from diagrams.k8s.compute import Pod
from diagrams.k8s.storage import PV, PVC, StorageClass

with Diagram(
    "Simple EKS Architecture",
    filename="output/simple_eks",
    outformat="png",
    show=False, 
    direction="LR"):

    dns = Route53("dns")
    lb = ELB("lb")
    efs = EFS("efs")

    with Cluster("EKS Cluster"):
        ing = Ingress("ing-app") 
        svc = Service("svc")
        pv = PV("pv")
        sc = StorageClass("sc")
        
        apps = []
        for _ in range(3,0, -1):
            with Cluster(f"node-{_}"):
                pvc = PVC("pvc")
                pod = Pod("app")
            apps.append(svc >> pod >> pvc)
        apps << pv << sc
        
    sc << efs
    dns >> lb >> ing >> svc
    
    
