import aws_cdk as core
import aws_cdk.assertions as assertions

from ground_station_digital_twin_pipelines.ground_station_digital_twin_pipelines_stack import GroundStationDigitalTwinPipelinesStack

# example tests. To run these tests, uncomment this file along with the example
# resource in ground_station_digital_twin_pipelines/ground_station_digital_twin_pipelines_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = GroundStationDigitalTwinPipelinesStack(app, "ground-station-digital-twin-pipelines")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
