from kubernetes import client, config
import os

def test_k8s():
    k3s_config = "k3s_config.yaml"
    print(f"Checking {k3s_config}...")
    try:
        config.load_kube_config(config_file=k3s_config)
        v1 = client.CoreV1Api()
        print("Connected to K8s API!")
        nodes = v1.list_node()
        print(f"Found {len(nodes.items)} nodes.")
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    test_k8s()
