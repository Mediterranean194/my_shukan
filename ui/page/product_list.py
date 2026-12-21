import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QCheckBox,
    QMessageBox,
)

class ProductListPage(QWidget):
    """商品列表页（对应原项目 list.py）"""

    def __init__(self, parent=None):
        super().__init__(parent)
        # 模拟内存数据源：[编号, 标题, 图片路径, 价格, 库存, SKU, SPU]
        self.data_list = [
            ["1", "维达抽纸24包整箱", "", "49.90", "820", "SKU20260001", "SPU8801"],
            ["2", "海尔滚筒洗烘一体机", "", "2999.00", "156", "SKU20260002", "SPU8802"],
        ]

        self.init_ui()
        self.init_table()

    def make_btn_style(self, bg_color: str, hover_color: str) -> str:
        """通用圆角按钮样式"""
        return f"""
            QPushButton {{
                background-color: {bg_color};
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: {hover_color};
            }}
        """

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # 1. 顶部标题与操作栏
        top_layout = QHBoxLayout()

        title_label = QLabel("商品列表")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #2c3e50;")
        top_layout.addWidget(title_label)

        top_layout.addStretch()  # 弹簧把按钮推到最右边

        self.add_btn = QPushButton("添加商品")
        self.add_btn.setFixedSize(100, 36)
        self.add_btn.setStyleSheet(self.make_btn_style("#2ecc71", "#27ae60"))
        self.add_btn.clicked.connect(lambda: QMessageBox.information(self, "提示", "之后实现添加商品弹窗！"))
        top_layout.addWidget(self.add_btn)

        self.batch_del_btn = QPushButton("批量删除")
        self.batch_del_btn.setFixedSize(100, 36)
        self.batch_del_btn.setStyleSheet(self.make_btn_style("#f39c12", "#d68910"))
        self.batch_del_btn.clicked.connect(lambda: QMessageBox.information(self, "提示", "之后实现批量删除！"))
        top_layout.addWidget(self.batch_del_btn)

        main_layout.addLayout(top_layout)

        # 2. 表格主体
        self.table = QTableWidget()
        main_layout.addWidget(self.table)

    def init_table(self):
        headers = ["选择", "商品编号", "商品标题", "商品图片", "价格(元)", "库存数量", "SKU", "SPU", "操作"]
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)

        # 表格外观与交互设置
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)  # 禁止双击直接改表格
        self.table.verticalHeader().setVisible(False)                             # 隐藏左侧自带行号
        self.table.setAlternatingRowColors(True)                                  # 隔行变色，更易读

        # 列宽策略：大部分列自动平分，第0列(复选框)和第8列(操作按钮)固定宽度，避免按钮被挤扁
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(0, 55)
        header.setSectionResizeMode(8, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(8, 130)

        # 把初始数据渲染进表格
        for row_data in self.data_list:
            self.add_table_row(row_data)

    def add_table_row(self, data: list):
        """向表格末尾添加一行商品"""
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setRowHeight(row, 64)

        # 第 0 列：复选框控件
        checkbox = QCheckBox()
        self.table.setCellWidget(row, 0, checkbox)

        # 第 1~7 列：文字数据（对应 data[0] ~ data[6]）
        for col in range(1, 8):
            text = data[col - 1]
            # 第 3 列是图片路径，之后再换成缩略图，先显示占位文字
            if col == 3 and not text:
                text = "暂无图片"
            item = QTableWidgetItem(text)
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, col, item)

        # 第 8 列：放一个包含“修改 / 删除”两个按钮的小容器
        action_widget = QWidget()
        action_layout = QHBoxLayout(action_widget)
        action_layout.setContentsMargins(6, 0, 6, 0)
        action_layout.setSpacing(6)

        item_id = data[0]

        edit_btn = QPushButton("修改")
        edit_btn.setFixedSize(52, 28)
        edit_btn.setStyleSheet(self.make_btn_style("#3498db", "#2980b9"))
        edit_btn.clicked.connect(
            lambda checked=False, pid=item_id: QMessageBox.information(self, "提示", f"即将编辑商品 ID={pid}")
        )

        del_btn = QPushButton("删除")
        del_btn.setFixedSize(52, 28)
        del_btn.setStyleSheet(self.make_btn_style("#e74c3c", "#c0392b"))
        del_btn.clicked.connect(
            lambda checked=False, pid=item_id: QMessageBox.information(self, "提示", f"即将删除商品 ID={pid}")
        )

        action_layout.addWidget(edit_btn)
        action_layout.addWidget(del_btn)
        self.table.setCellWidget(row, 8, action_widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    page = ProductListPage()
    page.resize(1000, 600)
    page.show()
    sys.exit(app.exec())
