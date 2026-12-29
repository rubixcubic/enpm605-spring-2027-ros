cmake_minimum_required(VERSION 3.8)
project(patrol_interfaces)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# Generate the Python and C++ code of the action
rosidl_generate_interfaces(${PROJECT_NAME}
  "action/GoToGoal.action"
)

ament_package()
