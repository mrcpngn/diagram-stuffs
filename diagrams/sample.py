# sample.py
from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram(
        "Web Service", 
        show=False, 
        filename="output/web_service",
        outformat="png",
        direction="LR"
    ):
    ELB("lb") >> EC2("web") >> RDS("userdb")