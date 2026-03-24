# three-tier.py
from diagrams import Cluster, Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import ElastiCache, RDS
from diagrams.aws.network import ALB, ELB, Route53, Endpoint
from diagrams.aws.security import WAF

with Diagram(
        "Three Tier Architecture", 
        show=False, 
        filename="output/three_tier",
        outformat="png",
        direction="LR"
    ):
    
    dns = Route53("dns")
    lb = ALB("alb")
    waf = WAF("waf")
    app_lb = ELB("int-lb")
    db_endpoint = Endpoint("db-endpoint")
    
    with Cluster("Web Tier"):
        web_servers = [EC2("web1"), EC2("web2"), EC2("web3")]

    with Cluster("App Tier"):
        app_servers = [EC2("app1"), EC2("app2"), EC2("app3")]      
        
    with Cluster("DB Tier"):
        db_servers = [RDS("userdb")]
        db_servers - RDS("userdb ro")
        
    dns >> waf >> lb
    lb >> web_servers
    web_servers >> app_lb >> app_servers
    app_servers >> db_endpoint >> db_servers
    