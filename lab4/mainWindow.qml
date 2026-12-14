
import QtQuick 2.0
import QtQuick.Window 2.3

import "."

Window {
    id: root
    visible: true
    width: 800
    height: 650
    title: "Paint!"

    Component.onCompleted: {
        _backend.saveRequested.connect(saveCanvas)
        _backend.saveStatus.connect(function(message) { status.text = message })
        _backend.start()
    }

    function saveCanvas(path) {
        _backend.save_result(canvas.available && canvas.save(path))
    }


    Rectangle {
        id: tools
        width: parent.width
        height: 175
        color: "#545454"

        property color paintColor: "#33B5E5"
        property int thickness: 1
        property int spacing: 4

        Column {
            spacing: tools.spacing
            anchors.centerIn: parent

            Row {
                spacing: tools.spacing
                anchors.horizontalCenter: parent.horizontalCenter

                Repeater {
                    model: ["#33B5E5", "#99CC00", "#FFBB33", "#FF4444"]
                    Square {
                        active: tools.paintColor === color
                        color: modelData
                        onClicked: tools.paintColor = color
                    }
                }
            }

            Row {
                spacing: tools.spacing
                anchors.horizontalCenter: parent.horizontalCenter

                Repeater {
                    model: [1,2,3,4,5]

                    Circle {
                        id: circle
                        active: tools.thickness === thickness
                        thickness: modelData
                        text: thickness
                        onClicked: tools.thickness = thickness
                    }
                }
            }

            Text {
                id: status
                anchors.horizontalCenter: parent.horizontalCenter
                color: "white"
                text: "Автосохранение каждые 5 секунд"
            }
        }

    }

    Canvas {
        id: canvas
        anchors {
            left: parent.left
            right: parent.right
            top: tools.bottom
            bottom: parent.bottom
            margins: 8
        }

        property real lastX
        property real lastY
        property var segments: []
        property bool initialized: false

        onPaint: {
            var ctx = getContext("2d")
            if (!initialized) {
                ctx.fillStyle = "white"
                ctx.fillRect(0, 0, width, height)
                initialized = true
            }
            ctx.lineCap = "round"
            for (var i = 0; i < segments.length; i++) {
                var line = segments[i]
                ctx.lineWidth = line.thickness
                ctx.strokeStyle = line.color
                ctx.beginPath()
                ctx.moveTo(line.x1, line.y1)
                ctx.lineTo(line.x2, line.y2)
                ctx.stroke()
            }
            segments = []
        }

        MouseArea {
            id: paint_area
            anchors.fill: parent

            onPressed: {
                canvas.lastX = mouseX
                canvas.lastY = mouseY
            }

            onPositionChanged: {
                if (!pressed)
                    return
                canvas.segments.push({x1: canvas.lastX, y1: canvas.lastY,
                                      x2: mouseX, y2: mouseY,
                                      color: tools.paintColor, thickness: tools.thickness})
                canvas.lastX = mouseX
                canvas.lastY = mouseY
                canvas.requestPaint()
            }
        }
    }
}
