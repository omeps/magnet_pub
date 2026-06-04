# Copyright 2016 Open Source Robotics Foundation, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import rclpy
import serial
import struct
from rclpy.node import Node

from std_msgs.msg import Float32


class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_x = self.create_publisher(Float32, 'mag/x', 10)
        self.publisher_y = self.create_publisher(Float32, 'mag/y', 10)
        self.publisher_z = self.create_publisher(Float32, 'mag/z', 10)
        timer_period = 0.03  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0
        self.ser = serial.Serial("/dev/ttyACM0",baudrate=115200,timeout = 0.1) # in future should provide clarg for path

    def timer_callback(self):
        self.ser.write(bytes('\n',"utf-8"))
        line = self.ser.read(14)
        print(line)
        if (len(line) == 0): return
        while (len(line) < 14): line.append(self.ser.read(14 - len(line)))
        if (len(line) < 14): return
        print("publish")
        (err, x, y, z) = struct.unpack('=bfffx', line)
        print(x,y,z)
        msg = Float32()
        msg.data = x
        self.publisher_x.publish(msg)
        msg = Float32()
        msg.data = y
        self.publisher_y.publish(msg)
        msg = Float32()
        msg.data = z
        self.publisher_z.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
