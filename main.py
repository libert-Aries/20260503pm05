import tkinter as tk
from tkinter import ttk, messagebox

from converter_logic import BaseConverterLogic
from history_manager import HistoryManager


class BaseConverterApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("进制转换计算器")
        self.root.geometry("600x530")
        self.root.resizable(True, True)
        
        self.converter_logic = BaseConverterLogic()
        self.history_manager = HistoryManager()
        
        self.is_updating = False
        self.last_valid_values = {'dec': '', 'bin': '', 'oct': '', 'hex': ''}
        
        self.setup_ui()
        self.refresh_history_display()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def on_closing(self):
        self._try_save_current_values()
        self.root.destroy()
    
    def _try_save_current_values(self):
        current_values = {
            'dec': self.dec_var.get(),
            'bin': self.bin_var.get(),
            'oct': self.oct_var.get(),
            'hex': self.hex_var.get()
        }
        
        dec_value = current_values['dec']
        if not dec_value or dec_value in ["-", "+"]:
            return
        
        if current_values != self.last_valid_values:
            if self.history_manager.add_record(
                current_values['dec'],
                current_values['bin'],
                current_values['oct'],
                current_values['hex'],
                "自动保存"
            ):
                self.last_valid_values = current_values.copy()
        
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        ttk.Label(main_frame, text="进制转换计算器", font=("Arial", 16, "bold")).grid(
            row=0, column=0, columnspan=3, pady=(0, 10))
        
        input_frame = ttk.LabelFrame(main_frame, text="输入区域", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="十进制 (0-9, ±):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.dec_var = tk.StringVar()
        self.dec_entry = ttk.Entry(input_frame, textvariable=self.dec_var, font=("Consolas", 12))
        self.dec_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        self.dec_var.trace_add('write', lambda *args: self.on_entry_change('dec'))
        self.dec_entry.bind('<FocusOut>', lambda e: self.on_focus_out('dec'))
        
        ttk.Label(input_frame, text="二进制 (0-1, ±):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.bin_var = tk.StringVar()
        self.bin_entry = ttk.Entry(input_frame, textvariable=self.bin_var, font=("Consolas", 12))
        self.bin_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        self.bin_var.trace_add('write', lambda *args: self.on_entry_change('bin'))
        self.bin_entry.bind('<FocusOut>', lambda e: self.on_focus_out('bin'))
        
        ttk.Label(input_frame, text="八进制 (0-7, ±):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.oct_var = tk.StringVar()
        self.oct_entry = ttk.Entry(input_frame, textvariable=self.oct_var, font=("Consolas", 12))
        self.oct_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        self.oct_var.trace_add('write', lambda *args: self.on_entry_change('oct'))
        self.oct_entry.bind('<FocusOut>', lambda e: self.on_focus_out('oct'))
        
        ttk.Label(input_frame, text="十六进制 (0-9, A-F, ±):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.hex_var = tk.StringVar()
        self.hex_entry = ttk.Entry(input_frame, textvariable=self.hex_var, font=("Consolas", 12))
        self.hex_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        self.hex_var.trace_add('write', lambda *args: self.on_entry_change('hex'))
        self.hex_entry.bind('<FocusOut>', lambda e: self.on_focus_out('hex'))
        
        self.status_var = tk.StringVar()
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var, foreground="red")
        self.status_label.grid(row=2, column=0, columnspan=3, pady=2)
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=3, column=0, columnspan=3, pady=5)
        
        ttk.Button(btn_frame, text="清空所有", command=self.clear_all).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="添加到历史", command=self.add_to_history).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="清空历史", command=self.clear_history).grid(row=0, column=2, padx=5)
        
        history_frame = ttk.LabelFrame(main_frame, text="转换历史（双击恢复）", padding="10")
        history_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        history_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(0, weight=1)
        
        columns = ("time", "source", "value", "result")
        self.history_tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=6)
        
        self.history_tree.heading("time", text="时间")
        self.history_tree.heading("source", text="来源")
        self.history_tree.heading("value", text="原值")
        self.history_tree.heading("result", text="转换结果")
        
        self.history_tree.column("time", width=100)
        self.history_tree.column("source", width=70)
        self.history_tree.column("value", width=120)
        self.history_tree.column("result", width=220)
        
        scrollbar = ttk.Scrollbar(history_frame, orient=tk.VERTICAL, command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.history_tree.bind("<Double-1>", self.on_history_double_click)
        
        main_frame.rowconfigure(4, weight=1)
        
        self.style = ttk.Style()
        self.style.configure('Valid.TEntry', fieldbackground='white')
        self.style.configure('Invalid.TEntry', fieldbackground='#FFE0E0')
        
    def get_entry(self, source):
        if source == 'dec':
            return self.dec_entry
        elif source == 'bin':
            return self.bin_entry
        elif source == 'oct':
            return self.oct_entry
        else:
            return self.hex_entry
    
    def set_entry_valid_style(self, entry, is_valid):
        if is_valid:
            entry.configure(style='Valid.TEntry')
        else:
            entry.configure(style='Invalid.TEntry')
    
    def set_status_message(self, message=''):
        self.status_var.set(message)
    
    def get_base_name(self, base):
        names = {2: '二进制', 8: '八进制', 10: '十进制', 16: '十六进制'}
        return names.get(base, '未知')
    
    def get_base_from_source(self, source):
        bases = {'dec': 10, 'bin': 2, 'oct': 8, 'hex': 16}
        return bases.get(source, 10)
    
    def on_entry_change(self, source):
        if self.is_updating:
            return
        
        self.is_updating = True
        entry = self.get_entry(source)
        base = self.get_base_from_source(source)
        
        try:
            if source == 'dec':
                value = self.dec_var.get()
                if not value or value in ["-", "+"]:
                    self.set_entry_valid_style(entry, True)
                    self.set_status_message()
                    if value in ["-", "+"]:
                        self.bin_var.set(value)
                        self.oct_var.set(value)
                        self.hex_var.set(value)
                    return
                
                if not self.converter_logic.validate_input(value, base):
                    self.set_entry_valid_style(entry, False)
                    self.set_status_message(f"错误：{self.get_base_name(base)} 输入包含无效字符！")
                    return
                
                self.set_entry_valid_style(entry, True)
                self.set_status_message()
                
                result = self.converter_logic.convert_all_from_decimal(value)
                if result:
                    self.bin_var.set(result['bin'])
                    self.oct_var.set(result['oct'])
                    self.hex_var.set(result['hex'])
                    
            elif source == 'bin':
                value = self.bin_var.get()
                if not value or value in ["-", "+"]:
                    self.set_entry_valid_style(entry, True)
                    self.set_status_message()
                    if value in ["-", "+"]:
                        self.dec_var.set(value)
                        self.oct_var.set(value)
                        self.hex_var.set(value)
                    return
                
                if not self.converter_logic.validate_input(value, base):
                    self.set_entry_valid_style(entry, False)
                    self.set_status_message(f"错误：{self.get_base_name(base)} 输入包含无效字符！")
                    return
                
                self.set_entry_valid_style(entry, True)
                self.set_status_message()
                
                result = self.converter_logic.convert_all_from_bin(value)
                if result:
                    self.dec_var.set(result['dec'])
                    self.oct_var.set(result['oct'])
                    self.hex_var.set(result['hex'])
                    
            elif source == 'oct':
                value = self.oct_var.get()
                if not value or value in ["-", "+"]:
                    self.set_entry_valid_style(entry, True)
                    self.set_status_message()
                    if value in ["-", "+"]:
                        self.dec_var.set(value)
                        self.bin_var.set(value)
                        self.hex_var.set(value)
                    return
                
                if not self.converter_logic.validate_input(value, base):
                    self.set_entry_valid_style(entry, False)
                    self.set_status_message(f"错误：{self.get_base_name(base)} 输入包含无效字符！")
                    return
                
                self.set_entry_valid_style(entry, True)
                self.set_status_message()
                
                result = self.converter_logic.convert_all_from_oct(value)
                if result:
                    self.dec_var.set(result['dec'])
                    self.bin_var.set(result['bin'])
                    self.hex_var.set(result['hex'])
                    
            elif source == 'hex':
                value = self.hex_var.get()
                if not value or value in ["-", "+"]:
                    self.set_entry_valid_style(entry, True)
                    self.set_status_message()
                    if value in ["-", "+"]:
                        self.dec_var.set(value)
                        self.bin_var.set(value)
                        self.oct_var.set(value)
                    return
                
                if not self.converter_logic.validate_input(value, base):
                    self.set_entry_valid_style(entry, False)
                    self.set_status_message(f"错误：{self.get_base_name(base)} 输入包含无效字符！")
                    return
                
                self.set_entry_valid_style(entry, True)
                self.set_status_message()
                
                result = self.converter_logic.convert_all_from_hex(value)
                if result:
                    self.dec_var.set(result['dec'])
                    self.bin_var.set(result['bin'])
                    self.oct_var.set(result['oct'])
                    
        finally:
            self.is_updating = False
    
    def on_focus_out(self, source):
        current_values = {
            'dec': self.dec_var.get(),
            'bin': self.bin_var.get(),
            'oct': self.oct_var.get(),
            'hex': self.hex_var.get()
        }
        
        dec_value = current_values['dec']
        if not dec_value or dec_value in ["-", "+"]:
            return
        
        if current_values != self.last_valid_values:
            if self.history_manager.add_record(
                current_values['dec'],
                current_values['bin'],
                current_values['oct'],
                current_values['hex'],
                "自动保存"
            ):
                self.last_valid_values = current_values.copy()
                self.refresh_history_display()
    
    def clear_all(self):
        self.is_updating = True
        self.dec_var.set("")
        self.bin_var.set("")
        self.oct_var.set("")
        self.hex_var.set("")
        self.set_status_message()
        
        for entry in [self.dec_entry, self.bin_entry, self.oct_entry, self.hex_entry]:
            self.set_entry_valid_style(entry, True)
        
        self.is_updating = False
    
    def add_to_history(self):
        dec_value = self.dec_var.get()
        bin_value = self.bin_var.get()
        oct_value = self.oct_var.get()
        hex_value = self.hex_var.get()
        
        if not dec_value or dec_value in ["-", "+"]:
            messagebox.showwarning("提示", "请先输入有效的数字！")
            return
        
        if self.history_manager.add_record(dec_value, bin_value, oct_value, hex_value, "手动添加"):
            self.last_valid_values = {
                'dec': dec_value,
                'bin': bin_value,
                'oct': oct_value,
                'hex': hex_value
            }
            self.refresh_history_display()
            messagebox.showinfo("成功", "已添加到历史记录！")
    
    def refresh_history_display(self):
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        for item in self.history_manager.get_all_records():
            self.history_tree.insert("", tk.END, values=(
                item["time"],
                item["source"],
                item["value"],
                item["result"]
            ))
    
    def clear_history(self):
        if messagebox.askyesno("确认", "确定要清空所有历史记录吗？"):
            self.history_manager.clear_all()
            self.refresh_history_display()
    
    def on_history_double_click(self, event):
        selection = self.history_tree.selection()
        if not selection:
            return
        
        index = self.history_tree.index(selection[0])
        item = self.history_manager.get_record(index)
        
        if item:
            self.is_updating = True
            self.dec_var.set(item["value"])
            self.bin_var.set(item["bin"])
            self.oct_var.set(item["oct"])
            self.hex_var.set(item["hex"])
            
            self.last_valid_values = {
                'dec': item["value"],
                'bin': item["bin"],
                'oct': item["oct"],
                'hex': item["hex"]
            }
            
            for entry in [self.dec_entry, self.bin_entry, self.oct_entry, self.hex_entry]:
                self.set_entry_valid_style(entry, True)
            self.set_status_message()
            
            self.is_updating = False
    
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = BaseConverterApp()
    app.run()
