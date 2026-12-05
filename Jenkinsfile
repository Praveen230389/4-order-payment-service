@Library('jenkins-shared-library@main') _

buildAndDeployService(
  serviceName: 'order-payment',
  ecrRepo: 'ecommerce-order-payment',
  helmValuesFile: '5-gitops-infra-and-helm/helm-charts/ecommerce-microservice-chart/values-orders.yaml',
  awsRegion: 'ap-south-1',
  testCommand: 'python3 -m py_compile app/main.py',
  sonarProjectKey: 'ecommerce-order-payment-service',
  gitopsRepoUrl: 'github.com/Praveen230389/5-gitops-infra-and-helm.git'
)
