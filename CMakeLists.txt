cmake_minimum_required(VERSION 3.8)
project(tensegrity)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)

set(message_files
  "msg/Action.msg"
  "msg/ActionHybridMPPI.msg"
  "msg/Imu.msg"
  "msg/ImuStamped.msg"
  "msg/Info.msg"
  "msg/Motor.msg"
  "msg/MotorsStamped.msg"
  "msg/Node.msg"
  "msg/NodesStamped.msg"
  "msg/PoseStateStamped.msg"
  "msg/Sensor.msg"
  "msg/SensorsStamped.msg"
  "msg/StampedIndex.msg"
  "msg/State.msg"
  "msg/TensegrityStamped.msg"
  "msg/Trajectory.msg"
)

set(service_files
  "srv/GetBarHeight.srv"
  "srv/GetPose.srv"
  "srv/InitTracker.srv"
)

rosidl_generate_interfaces(${PROJECT_NAME}
  ${message_files}
  ${service_files}
  DEPENDENCIES geometry_msgs sensor_msgs std_msgs
)

ament_export_dependencies(rosidl_default_runtime)

# Install the ROS 2 controller as a runnable ROS package executable.
install(PROGRAMS
  src/run_tensegrity_Astar_ros2.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}/launch
)

ament_package()
