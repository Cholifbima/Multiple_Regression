"""
Program Analisis Regresi Linear Berganda dengan GUI
Menampilkan perhitungan step-by-step yang lengkap dan detail
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class MultipleLinearRegressionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Analisis Regresi Linear Berganda")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f0f0f0')
        
        # Data storage
        self.X = None
        self.Y = None
        self.beta = None
        self.results = {}
        
        # Create main container
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg='#4a5f7f', height=70)
        title_frame.pack(fill='x', padx=0, pady=0)
        
        title_label = tk.Label(
            title_frame, 
            text="Analisis Regresi Linear Berganda",
            font=('Arial', 18, 'bold'),
            bg='#4a5f7f',
            fg='white'
        )
        title_label.pack(pady=15)
        
        subtitle_label = tk.Label(
            title_frame,
            text="Program Perhitungan Step-by-Step",
            font=('Arial', 10),
            bg='#4a5f7f',
            fg='white'
        )
        subtitle_label.pack()
        
        # Main content area with notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Input Data
        self.tab_input = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.tab_input, text='Input Data')
        self.create_input_tab()
        
        # Tab 2: Hasil Perhitungan
        self.tab_results = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.tab_results, text='Hasil Perhitungan')
        self.create_results_tab()
        
        # Tab 3: Visualisasi
        self.tab_viz = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.tab_viz, text='Grafik & Visualisasi')
        self.create_viz_tab()
        
        # Tab 4: Prediksi
        self.tab_predict = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.tab_predict, text='Prediksi')
        self.create_predict_tab()
        
    def create_input_tab(self):
        # Left panel - Data input
        left_frame = tk.Frame(self.tab_input, bg='white', width=500)
        left_frame.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        
        # Sample data buttons
        button_frame = tk.Frame(left_frame, bg='white')
        button_frame.pack(fill='x', pady=10)
        
        tk.Label(
            button_frame, 
            text="Pilih Sumber Data:",
            font=('Arial', 11, 'bold'),
            bg='white'
        ).pack(anchor='w', pady=5)
        
        btn_style = {'font': ('Arial', 9), 'width': 22, 'height': 2}
        
        tk.Button(
            button_frame,
            text="Data Contoh: Mobil Bekas",
            command=self.load_car_data,
            bg='#5b7fa6',
            fg='white',
            **btn_style
        ).pack(pady=4, fill='x')
        
        tk.Button(
            button_frame,
            text="Data Contoh: Harga Rumah",
            command=self.load_house_data,
            bg='#5b7fa6',
            fg='white',
            **btn_style
        ).pack(pady=4, fill='x')
        
        tk.Button(
            button_frame,
            text="Input Data Manual",
            command=self.manual_input,
            bg='#7a8a99',
            fg='white',
            **btn_style
        ).pack(pady=4, fill='x')
        
        tk.Button(
            button_frame,
            text="Import dari CSV/Excel",
            command=self.import_file,
            bg='#7a8a99',
            fg='white',
            **btn_style
        ).pack(pady=4, fill='x')
        
        # Data preview area
        preview_frame = tk.Frame(left_frame, bg='white')
        preview_frame.pack(fill='both', expand=True, pady=10)
        
        tk.Label(
            preview_frame,
            text="Preview Data:",
            font=('Arial', 11, 'bold'),
            bg='white'
        ).pack(anchor='w', pady=5)
        
        # Treeview for data preview
        self.tree_frame = tk.Frame(preview_frame, bg='white')
        self.tree_frame.pack(fill='both', expand=True)
        
        # Scrollbars
        tree_scroll_y = tk.Scrollbar(self.tree_frame)
        tree_scroll_y.pack(side='right', fill='y')
        
        tree_scroll_x = tk.Scrollbar(self.tree_frame, orient='horizontal')
        tree_scroll_x.pack(side='bottom', fill='x')
        
        self.data_tree = ttk.Treeview(
            self.tree_frame,
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set,
            height=15
        )
        self.data_tree.pack(fill='both', expand=True)
        
        tree_scroll_y.config(command=self.data_tree.yview)
        tree_scroll_x.config(command=self.data_tree.xview)
        
        # Right panel - Info and Calculate button
        right_frame = tk.Frame(self.tab_input, bg='white', width=400)
        right_frame.pack(side='right', fill='both', padx=10, pady=10)
        
        info_frame = tk.LabelFrame(
            right_frame,
            text="Informasi Data",
            font=('Arial', 10, 'bold'),
            bg='white',
            fg='#333333'
        )
        info_frame.pack(fill='both', expand=True, pady=10)
        
        self.info_text = scrolledtext.ScrolledText(
            info_frame,
            wrap=tk.WORD,
            width=40,
            height=20,
            font=('Courier', 9),
            bg='#f5f5f5'
        )
        self.info_text.pack(padx=10, pady=10, fill='both', expand=True)
        
        # Calculate button
        calc_btn_frame = tk.Frame(right_frame, bg='white')
        calc_btn_frame.pack(fill='x', pady=10)
        
        self.calc_button = tk.Button(
            calc_btn_frame,
            text="HITUNG REGRESI",
            command=self.calculate_regression,
            font=('Arial', 12, 'bold'),
            bg='#5b8a72',
            fg='white',
            height=2
        )
        self.calc_button.pack(fill='x', padx=10)
        
        # Initial info
        self.update_info("Silakan pilih data contoh atau input data manual untuk memulai.")
        
    def create_results_tab(self):
        # Create scrolled text for results
        result_frame = tk.Frame(self.tab_results, bg='white')
        result_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Toolbar
        toolbar = tk.Frame(result_frame, bg='white')
        toolbar.pack(fill='x', pady=5)
        
        tk.Button(
            toolbar,
            text="Simpan Hasil",
            command=self.save_results,
            font=('Arial', 9),
            bg='#5b7fa6',
            fg='white'
        ).pack(side='left', padx=5)
        
        tk.Button(
            toolbar,
            text="Print",
            command=self.print_results,
            font=('Arial', 9),
            bg='#7a8a99',
            fg='white'
        ).pack(side='left', padx=5)
        
        # Results text area
        self.results_text = scrolledtext.ScrolledText(
            result_frame,
            wrap=tk.WORD,
            font=('Courier', 9),
            bg='#f8f8f8',
            fg='#000000',
            insertbackground='black'
        )
        self.results_text.pack(fill='both', expand=True)
        
    def create_viz_tab(self):
        # Create matplotlib figure
        viz_frame = tk.Frame(self.tab_viz, bg='white')
        viz_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Control panel
        control_frame = tk.Frame(viz_frame, bg='white')
        control_frame.pack(fill='x', pady=5)
        
        tk.Label(
            control_frame,
            text="Pilih Grafik:",
            font=('Arial', 11, 'bold'),
            bg='white'
        ).pack(side='left', padx=10)
        
        self.viz_type = tk.StringVar(value='scatter')
        
        viz_options = [
            ('Scatter Plot (Actual vs Predicted)', 'scatter'),
            ('Residual Plot', 'residual'),
            ('Distribution Plot', 'distribution'),
            ('All Plots', 'all')
        ]
        
        for text, value in viz_options:
            tk.Radiobutton(
                control_frame,
                text=text,
                variable=self.viz_type,
                value=value,
                command=self.update_visualization,
                font=('Arial', 9),
                bg='white'
            ).pack(side='left', padx=5)
        
        # Canvas for plots
        self.viz_canvas_frame = tk.Frame(viz_frame, bg='white')
        self.viz_canvas_frame.pack(fill='both', expand=True)
        
    def create_predict_tab(self):
        predict_frame = tk.Frame(self.tab_predict, bg='white')
        predict_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(
            predict_frame,
            text="Prediksi dengan Data Baru",
            font=('Arial', 14, 'bold'),
            bg='white',
            fg='#333333'
        ).pack(pady=15)
        
        # Input fields frame
        self.predict_inputs_frame = tk.Frame(predict_frame, bg='white')
        self.predict_inputs_frame.pack(pady=20)
        
        # Result frame
        result_frame = tk.LabelFrame(
            predict_frame,
            text="Hasil Prediksi",
            font=('Arial', 12, 'bold'),
            bg='white'
        )
        result_frame.pack(fill='both', expand=True, pady=20)
        
        self.predict_result_text = scrolledtext.ScrolledText(
            result_frame,
            wrap=tk.WORD,
            height=10,
            font=('Courier', 9),
            bg='#f8f8f8'
        )
        self.predict_result_text.pack(padx=10, pady=10, fill='both', expand=True)
        
    def update_info(self, text):
        self.info_text.delete('1.0', tk.END)
        self.info_text.insert('1.0', text)
        
    def load_car_data(self):
        """Load sample car data"""
        self.X = np.array([
            [1, 20],
            [2, 35],
            [3, 50],
            [4, 65],
            [5, 80],
            [2, 30],
            [3, 45],
            [6, 95],
            [4, 70],
            [5, 85],
        ])
        self.Y = np.array([280, 250, 220, 190, 160, 260, 210, 140, 180, 155])
        self.var_names = ['Umur (tahun)', 'Jarak Tempuh (ribu km)']
        self.y_name = 'Harga (juta Rp)'
        
        self.display_data()
        self.update_info(
            "DATA MOBIL BEKAS\n\n"
            f"Jumlah data: {len(self.Y)}\n"
            f"Variabel X1: {self.var_names[0]}\n"
            f"Variabel X2: {self.var_names[1]}\n"
            f"Variabel Y: {self.y_name}\n\n"
            "Klik 'HITUNG REGRESI' untuk memulai perhitungan."
        )
        
    def load_house_data(self):
        """Load sample house data"""
        self.X = np.array([
            [50, 2],
            [60, 2],
            [75, 3],
            [85, 3],
            [100, 3],
            [70, 2],
            [90, 3],
            [110, 4],
            [65, 2],
            [95, 3],
        ])
        self.Y = np.array([5.5, 6.2, 8.0, 9.5, 10.5, 7.5, 9.8, 12.0, 7.0, 10.0])
        self.var_names = ['Luas (m2)', 'Kamar Tidur']
        self.y_name = 'Harga (ratus juta)'
        
        self.display_data()
        self.update_info(
            "DATA HARGA RUMAH\n\n"
            f"Jumlah data: {len(self.Y)}\n"
            f"Variabel X1: {self.var_names[0]}\n"
            f"Variabel X2: {self.var_names[1]}\n"
            f"Variabel Y: {self.y_name}\n\n"
            "Klik 'HITUNG REGRESI' untuk memulai perhitungan."
        )
        
    def display_data(self):
        """Display data in treeview"""
        # Clear existing data
        for item in self.data_tree.get_children():
            self.data_tree.delete(item)
        
        # Setup columns
        columns = ['No'] + self.var_names + [self.y_name]
        self.data_tree['columns'] = columns
        self.data_tree['show'] = 'headings'
        
        # Setup headers
        for col in columns:
            self.data_tree.heading(col, text=col)
            self.data_tree.column(col, width=120, anchor='center')
        
        # Insert data
        for i in range(len(self.Y)):
            values = [i+1] + list(self.X[i]) + [self.Y[i]]
            self.data_tree.insert('', 'end', values=values)
            
    def manual_input(self):
        """Open dialog for manual input"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Input Data Manual")
        dialog.geometry("600x500")
        dialog.configure(bg='white')
        
        # Instructions
        tk.Label(
            dialog,
            text="Input Data Manual",
            font=('Arial', 14, 'bold'),
            bg='white'
        ).pack(pady=10)
        
        # Number of observations
        n_frame = tk.Frame(dialog, bg='white')
        n_frame.pack(pady=5)
        tk.Label(n_frame, text="Jumlah Data:", bg='white', width=15).pack(side='left')
        n_entry = tk.Entry(n_frame, width=10)
        n_entry.pack(side='left')
        n_entry.insert(0, "10")
        
        # Number of variables
        k_frame = tk.Frame(dialog, bg='white')
        k_frame.pack(pady=5)
        tk.Label(k_frame, text="Jumlah Variabel X:", bg='white', width=15).pack(side='left')
        k_entry = tk.Entry(k_frame, width=10)
        k_entry.pack(side='left')
        k_entry.insert(0, "2")
        
        # Text area for data
        tk.Label(
            dialog,
            text="Masukkan data (format: X1,X2,...,Y per baris):",
            bg='white',
            font=('Arial', 10)
        ).pack(pady=10)
        
        data_text = scrolledtext.ScrolledText(dialog, width=60, height=15)
        data_text.pack(padx=20, pady=10)
        
        # Sample data
        sample_data = """1,20,280
2,35,250
3,50,220
4,65,190
5,80,160
2,30,260
3,45,210
6,95,140
4,70,180
5,85,155"""
        data_text.insert('1.0', sample_data)
        
        def submit_manual_data():
            try:
                n = int(n_entry.get())
                k = int(k_entry.get())
                
                data_str = data_text.get('1.0', tk.END).strip()
                lines = data_str.split('\n')
                
                if len(lines) != n:
                    messagebox.showerror("Error", f"Jumlah baris data ({len(lines)}) tidak sesuai dengan n ({n})")
                    return
                
                data = []
                for line in lines:
                    values = [float(x.strip()) for x in line.split(',')]
                    if len(values) != k + 1:
                        messagebox.showerror("Error", f"Jumlah kolom tidak sesuai. Expected {k+1}, got {len(values)}")
                        return
                    data.append(values)
                
                data = np.array(data)
                self.X = data[:, :k]
                self.Y = data[:, k]
                
                self.var_names = [f'X{i+1}' for i in range(k)]
                self.y_name = 'Y'
                
                self.display_data()
                self.update_info(
                    f"DATA MANUAL\n\n"
                    f"Jumlah data: {n}\n"
                    f"Jumlah variabel X: {k}\n\n"
                    "Klik 'HITUNG REGRESI' untuk memulai perhitungan."
                )
                
                dialog.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Gagal memproses data: {str(e)}")
        
        tk.Button(
            dialog,
            text="Submit",
            command=submit_manual_data,
            bg='#5b8a72',
            fg='white',
            font=('Arial', 10, 'bold'),
            width=20
        ).pack(pady=10)
        
    def import_file(self):
        """Import data from CSV or Excel"""
        filename = filedialog.askopenfilename(
            title="Pilih File",
            filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                if filename.endswith('.csv'):
                    df = pd.read_csv(filename)
                else:
                    df = pd.read_excel(filename)
                
                # Assume last column is Y, rest are X
                self.X = df.iloc[:, :-1].values
                self.Y = df.iloc[:, -1].values
                self.var_names = list(df.columns[:-1])
                self.y_name = df.columns[-1]
                
                self.display_data()
                self.update_info(
                    f"DATA DARI FILE\n\n"
                    f"File: {filename.split('/')[-1]}\n"
                    f"Jumlah data: {len(self.Y)}\n"
                    f"Jumlah variabel X: {len(self.var_names)}\n\n"
                    "Klik 'HITUNG REGRESI' untuk memulai perhitungan."
                )
                
            except Exception as e:
                messagebox.showerror("Error", f"Gagal membaca file: {str(e)}")
                
    def calculate_regression(self):
        """Calculate multiple linear regression using deviation from mean formulas (like in YouTube tutorials)"""
        if self.X is None or self.Y is None:
            messagebox.showwarning("Perhatian", "Silakan input data terlebih dahulu.")
            return
        
        try:
            # Clear previous results
            self.results_text.delete('1.0', tk.END)
            
            n = len(self.Y)
            k = self.X.shape[1]
            
            # Get data
            X1 = self.X[:, 0]
            X2 = self.X[:, 1] if k > 1 else np.zeros(n)
            Y = self.Y
            
            # STEP 1: Calculate sums of raw data (huruf BESAR)
            sum_X1 = np.sum(X1)
            sum_X2 = np.sum(X2)
            sum_Y = np.sum(Y)
            sum_X1_sq = np.sum(X1 ** 2)
            sum_X2_sq = np.sum(X2 ** 2)
            sum_Y_sq = np.sum(Y ** 2)
            sum_X1_Y = np.sum(X1 * Y)
            sum_X2_Y = np.sum(X2 * Y)
            sum_X1_X2 = np.sum(X1 * X2)
            
            mean_X1 = sum_X1 / n
            mean_X2 = sum_X2 / n if k > 1 else 0
            mean_Y = sum_Y / n
            
            # STEP 2: Calculate deviations from mean (huruf kecil)
            # sum_x1² = sum_X1² - (sum_X1)²/n
            sum_x1_sq = sum_X1_sq - (sum_X1**2 / n)
            sum_x2_sq = sum_X2_sq - (sum_X2**2 / n)
            sum_y_sq = sum_Y_sq - (sum_Y**2 / n)
            sum_x1_y = sum_X1_Y - (sum_X1 * sum_Y / n)
            sum_x2_y = sum_X2_Y - (sum_X2 * sum_Y / n)
            sum_x1_x2 = sum_X1_X2 - (sum_X1 * sum_X2 / n)
            
            # STEP 3: Calculate b1 and b2 using formulas from report/YouTube
            # Denominator is same for both b1 and b2
            denominator = (sum_x1_sq * sum_x2_sq) - (sum_x1_x2**2)
            
            if k > 1:
                # b1 = [(sum_x2² * sum_x1y) - (sum_x2y * sum_x1x2)] / denominator
                numerator_b1 = (sum_x2_sq * sum_x1_y) - (sum_x2_y * sum_x1_x2)
                b1 = numerator_b1 / denominator
                
                # b2 = [(sum_x1² * sum_x2y) - (sum_x1y * sum_x1x2)] / denominator
                numerator_b2 = (sum_x1_sq * sum_x2_y) - (sum_x1_y * sum_x1_x2)
                b2 = numerator_b2 / denominator
                
                # b0 = mean_Y - b1*mean_X1 - b2*mean_X2
                b0 = mean_Y - b1*mean_X1 - b2*mean_X2
                
                self.beta = np.array([b0, b1, b2])
            else:
                # Simple linear regression (one variable)
                b1 = sum_x1_y / sum_x1_sq
                b0 = mean_Y - b1*mean_X1
                self.beta = np.array([b0, b1])
                numerator_b1 = sum_x1_y
                numerator_b2 = 0
                b2 = 0
            
            # Store calculation details for display
            self.calc_details = {
                'sum_X1': sum_X1,
                'sum_X2': sum_X2,
                'sum_Y': sum_Y,
                'sum_X1_sq': sum_X1_sq,
                'sum_X2_sq': sum_X2_sq,
                'sum_Y_sq': sum_Y_sq,
                'sum_X1_Y': sum_X1_Y,
                'sum_X2_Y': sum_X2_Y,
                'sum_X1_X2': sum_X1_X2,
                'mean_X1': mean_X1,
                'mean_X2': mean_X2,
                'mean_Y': mean_Y,
                'sum_x1_sq': sum_x1_sq,
                'sum_x2_sq': sum_x2_sq,
                'sum_y_sq': sum_y_sq,
                'sum_x1_y': sum_x1_y,
                'sum_x2_y': sum_x2_y,
                'sum_x1_x2': sum_x1_x2,
                'denominator': denominator,
                'numerator_b1': numerator_b1,
                'numerator_b2': numerator_b2 if k > 1 else 0,
                'b0': self.beta[0],
                'b1': self.beta[1],
                'b2': self.beta[2] if k > 1 else 0
            }
            
            # Predictions and residuals
            if k > 1:
                Y_pred = self.beta[0] + self.beta[1]*X1 + self.beta[2]*X2
            else:
                Y_pred = self.beta[0] + self.beta[1]*X1
            residuals = self.Y - Y_pred
            
            # Sum of squares
            SST = np.sum((self.Y - np.mean(self.Y))**2)
            SSE = np.sum(residuals**2)
            SSR = SST - SSE
            
            # R-squared
            R2 = 1 - (SSE / SST)
            R2_adj = 1 - ((1 - R2) * (n - 1) / (n - k - 1))
            
            # Standard errors (using simple formula)
            MSE = SSE / (n - k - 1)
            SE = np.sqrt(MSE)
            
            # Calculate standard errors for each coefficient using simple formulas
            # se(b1) = SE / sqrt(sum_x1_sq)
            # se(b2) = SE / sqrt(sum_x2_sq)
            se_b1 = SE / np.sqrt(sum_x1_sq) if sum_x1_sq > 0 else 0
            se_b2 = SE / np.sqrt(sum_x2_sq) if sum_x2_sq > 0 else 0
            se_b0 = SE * np.sqrt((1/n) + (mean_X1**2/sum_x1_sq) + (mean_X2**2/sum_x2_sq))
            
            if k > 1:
                se_beta = np.array([se_b0, se_b1, se_b2])
            else:
                se_beta = np.array([se_b0, se_b1])
            
            # T-statistics
            t_stat = self.beta / se_beta
            
            # F-statistic
            MSR = SSR / k
            F_stat = MSR / MSE
            
            # Store results
            self.results = {
                'beta': self.beta,
                'Y_pred': Y_pred,
                'residuals': residuals,
                'R2': R2,
                'R2_adj': R2_adj,
                'SST': SST,
                'SSR': SSR,
                'SSE': SSE,
                'MSE': MSE,
                'SE': SE,
                'se_beta': se_beta,
                't_stat': t_stat,
                'F_stat': F_stat,
                'n': n,
                'k': k
            }
            
            # Display results
            self.display_results()
            
            # Update visualization
            self.update_visualization()
            
            # Setup prediction inputs
            self.setup_prediction_inputs()
            
            # Switch to results tab
            self.notebook.select(self.tab_results)
            
            messagebox.showinfo("Selesai", "Perhitungan selesai. Lihat tab Hasil Perhitungan dan Visualisasi untuk detail.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
            import traceback
            traceback.print_exc()
            
    def display_results(self):
        """Display calculation results with DETAILED step-by-step tables"""
        output = []
        output.append("="*100)
        output.append(" "*25 + "HASIL PERHITUNGAN REGRESI LINEAR BERGANDA")
        output.append("="*100)
        output.append("")
        
        n = self.results['n']
        k = self.results['k']
        
        # LANGKAH 1: Data Table with all computations
        output.append("="*100)
        output.append("LANGKAH 1: TABEL DATA DAN PERHITUNGAN DASAR")
        output.append("="*100)
        output.append("")
        
        # Create detailed data table
        X1 = self.X[:, 0]
        X2 = self.X[:, 1] if k > 1 else np.zeros(n)
        Y = self.Y
        
        # Calculate all needed values
        X1_sq = X1 ** 2
        X2_sq = X2 ** 2 if k > 1 else np.zeros(n)
        Y_sq = Y ** 2
        X1Y = X1 * Y
        X2Y = X2 * Y if k > 1 else np.zeros(n)
        X1X2 = X1 * X2 if k > 1 else np.zeros(n)
        
        # Header
        if k > 1:
            output.append(f"{'No':>4} {'X1':>10} {'X2':>10} {'Y':>10} {'X1²':>12} {'X2²':>12} {'Y²':>12} {'X1*Y':>12} {'X2*Y':>12} {'X1*X2':>12}")
            output.append("-"*100)
        else:
            output.append(f"{'No':>4} {'X1':>10} {'Y':>10} {'X1²':>12} {'Y²':>12} {'X1*Y':>12}")
            output.append("-"*70)
        
        # Data rows
        for i in range(n):
            if k > 1:
                output.append(f"{i+1:>4} {X1[i]:>10.2f} {X2[i]:>10.2f} {Y[i]:>10.2f} {X1_sq[i]:>12.2f} {X2_sq[i]:>12.2f} {Y_sq[i]:>12.2f} {X1Y[i]:>12.2f} {X2Y[i]:>12.2f} {X1X2[i]:>12.2f}")
            else:
                output.append(f"{i+1:>4} {X1[i]:>10.2f} {Y[i]:>10.2f} {X1_sq[i]:>12.2f} {Y_sq[i]:>12.2f} {X1Y[i]:>12.2f}")
        
        # Sum row
        if k > 1:
            output.append("-"*100)
            output.append(f"{'SUM':>4} {np.sum(X1):>10.2f} {np.sum(X2):>10.2f} {np.sum(Y):>10.2f} {np.sum(X1_sq):>12.2f} {np.sum(X2_sq):>12.2f} {np.sum(Y_sq):>12.2f} {np.sum(X1Y):>12.2f} {np.sum(X2Y):>12.2f} {np.sum(X1X2):>12.2f}")
            output.append(f"{'MEAN':>4} {np.mean(X1):>10.4f} {np.mean(X2):>10.4f} {np.mean(Y):>10.4f} {np.mean(X1_sq):>12.4f} {np.mean(X2_sq):>12.4f} {np.mean(Y_sq):>12.4f} {np.mean(X1Y):>12.4f} {np.mean(X2Y):>12.4f} {np.mean(X1X2):>12.4f}")
        else:
            output.append("-"*70)
            output.append(f"{'SUM':>4} {np.sum(X1):>10.2f} {np.sum(Y):>10.2f} {np.sum(X1_sq):>12.2f} {np.sum(Y_sq):>12.2f} {np.sum(X1Y):>12.2f}")
            output.append(f"{'MEAN':>4} {np.mean(X1):>10.4f} {np.mean(Y):>10.4f} {np.mean(X1_sq):>12.4f} {np.mean(Y_sq):>12.4f} {np.mean(X1Y):>12.4f}")
        
        output.append("")
        output.append("")
        
        # LANGKAH 2: Transformasi ke Deviasi dari Mean
        output.append("="*100)
        output.append("LANGKAH 2: PERHITUNGAN SUM OF SQUARES DAN CROSS PRODUCTS")
        output.append("="*100)
        output.append("")
        output.append("Untuk menghitung koefisien regresi, diperlukan nilai sum of squares dan")
        output.append("cross products yang telah disesuaikan (corrected).")
        output.append("")
        output.append("Notasi:")
        output.append("  - Huruf BESAR (X, Y) : Data asli")
        output.append("  - Huruf kecil (x, y) : Deviasi dari rata-rata")
        output.append("")
        output.append("Rumus:")
        output.append("-"*80)
        output.append("sum_x1^2  = sum_X1^2  - (sum_X1)^2/n")
        output.append("sum_x2^2  = sum_X2^2  - (sum_X2)^2/n")
        output.append("sum_y^2   = sum_Y^2   - (sum_Y)^2/n")
        output.append("sum_x1*y  = sum_X1*Y  - (sum_X1)(sum_Y)/n")
        output.append("sum_x2*y  = sum_X2*Y  - (sum_X2)(sum_Y)/n")
        output.append("sum_x1*x2 = sum_X1*X2 - (sum_X1)(sum_X2)/n")
        output.append("")
        
        # Detail perhitungan transformasi
        output.append("Hasil Perhitungan:")
        output.append("-"*80)
        
        sum_X1 = self.calc_details['sum_X1']
        sum_X2 = self.calc_details['sum_X2']
        sum_Y = self.calc_details['sum_Y']
        sum_X1_sq = self.calc_details['sum_X1_sq']
        sum_X2_sq = self.calc_details['sum_X2_sq']
        sum_X1_X2 = self.calc_details['sum_X1_X2']
        sum_X1_Y = self.calc_details['sum_X1_Y']
        sum_X2_Y = self.calc_details['sum_X2_Y']
        
        sum_x1_sq = self.calc_details['sum_x1_sq']
        sum_x2_sq = self.calc_details['sum_x2_sq']
        sum_x1_y = self.calc_details['sum_x1_y']
        sum_x2_y = self.calc_details['sum_x2_y']
        sum_x1_x2 = self.calc_details['sum_x1_x2']
        
        output.append(f"sum_x1^2  = {sum_X1_sq:.2f} - ({sum_X1:.2f})^2/{n} = {sum_X1_sq:.2f} - {sum_X1**2/n:.2f} = {sum_x1_sq:.4f}")
        output.append(f"sum_x2^2  = {sum_X2_sq:.2f} - ({sum_X2:.2f})^2/{n} = {sum_X2_sq:.2f} - {sum_X2**2/n:.2f} = {sum_x2_sq:.4f}")
        output.append(f"sum_x1*y  = {sum_X1_Y:.2f} - ({sum_X1:.2f})({sum_Y:.2f})/{n} = {sum_X1_Y:.2f} - {sum_X1*sum_Y/n:.2f} = {sum_x1_y:.4f}")
        output.append(f"sum_x2*y  = {sum_X2_Y:.2f} - ({sum_X2:.2f})({sum_Y:.2f})/{n} = {sum_X2_Y:.2f} - {sum_X2*sum_Y/n:.2f} = {sum_x2_y:.4f}")
        output.append(f"sum_x1*x2 = {sum_X1_X2:.2f} - ({sum_X1:.2f})({sum_X2:.2f})/{n} = {sum_X1_X2:.2f} - {sum_X1*sum_X2/n:.2f} = {sum_x1_x2:.4f}")
        output.append("")
        output.append("")
        
        # LANGKAH 3: Hitung b1 dan b2
        output.append("="*100)
        output.append("LANGKAH 3: PERHITUNGAN KOEFISIEN REGRESI")
        output.append("="*100)
        output.append("")
        output.append("Dengan menggunakan metode Least Squares, koefisien regresi dihitung")
        output.append("menggunakan rumus berikut:")
        output.append("")
        output.append("       (sum_x2^2 * sum_x1*y) - (sum_x2*y * sum_x1*x2)")
        output.append("b1 = -----------------------------------------------")
        output.append("       (sum_x1^2 * sum_x2^2) - (sum_x1*x2)^2")
        output.append("")
        output.append("       (sum_x1^2 * sum_x2*y) - (sum_x1*y * sum_x1*x2)")
        output.append("b2 = -----------------------------------------------")
        output.append("       (sum_x1^2 * sum_x2^2) - (sum_x1*x2)^2")
        output.append("")
        output.append("a  = mean_Y - b1*mean_X1 - b2*mean_X2")
        output.append("")
        
        # Detail perhitungan b1
        denominator = self.calc_details['denominator']
        numerator_b1 = self.calc_details['numerator_b1']
        numerator_b2 = self.calc_details['numerator_b2']
        b0 = self.calc_details['b0']
        b1 = self.calc_details['b1']
        b2 = self.calc_details['b2']
        mean_X1 = self.calc_details['mean_X1']
        mean_X2 = self.calc_details['mean_X2']
        mean_Y = self.calc_details['mean_Y']
        
        output.append("Perhitungan b1:")
        output.append("-"*80)
        output.append(f"Pembilang   = (sum_x2^2)(sum_x1*y) - (sum_x2*y)(sum_x1*x2)")
        output.append(f"            = ({sum_x2_sq:.4f})({sum_x1_y:.4f}) - ({sum_x2_y:.4f})({sum_x1_x2:.4f})")
        output.append(f"            = {sum_x2_sq * sum_x1_y:.4f} - {sum_x2_y * sum_x1_x2:.4f}")
        output.append(f"            = {numerator_b1:.6f}")
        output.append("")
        output.append(f"Penyebut    = (sum_x1^2)(sum_x2^2) - (sum_x1*x2)^2")
        output.append(f"            = ({sum_x1_sq:.4f})({sum_x2_sq:.4f}) - ({sum_x1_x2:.4f})^2")
        output.append(f"            = {sum_x1_sq * sum_x2_sq:.4f} - {sum_x1_x2**2:.4f}")
        output.append(f"            = {denominator:.6f}")
        output.append("")
        output.append(f"b1          = {numerator_b1:.6f} / {denominator:.6f}")
        output.append(f"b1          = {b1:.6f}")
        output.append("")
        output.append("")
        
        output.append("Perhitungan b2:")
        output.append("-"*80)
        output.append(f"Pembilang   = (sum_x1^2)(sum_x2*y) - (sum_x1*y)(sum_x1*x2)")
        output.append(f"            = ({sum_x1_sq:.4f})({sum_x2_y:.4f}) - ({sum_x1_y:.4f})({sum_x1_x2:.4f})")
        output.append(f"            = {sum_x1_sq * sum_x2_y:.4f} - {sum_x1_y * sum_x1_x2:.4f}")
        output.append(f"            = {numerator_b2:.6f}")
        output.append("")
        output.append(f"Penyebut    = {denominator:.6f} (sama dengan b1)")
        output.append("")
        output.append(f"b2          = {numerator_b2:.6f} / {denominator:.6f}")
        output.append(f"b2          = {b2:.6f}")
        output.append("")
        output.append("")
        
        output.append("Perhitungan a (Intercept):")
        output.append("-"*80)
        output.append(f"a = mean_Y - b1*mean_X1 - b2*mean_X2")
        output.append(f"a = {mean_Y:.4f} - ({b1:.6f})({mean_X1:.4f}) - ({b2:.6f})({mean_X2:.4f})")
        output.append(f"a = {mean_Y:.4f} - {b1*mean_X1:.4f} - {b2*mean_X2:.4f}")
        output.append(f"a = {b0:.6f}")
        output.append("")
        output.append("")
        
        # Hasil koefisien
        output.append("HASIL KOEFISIEN:")
        output.append("-"*80)
        output.append(f"a  (Intercept)      = {self.beta[0]:.6f}")
        for i, name in enumerate(self.var_names):
            output.append(f"b{i+1} ({name:<15}) = {self.beta[i+1]:.6f}")
        output.append("")
        output.append("")
        
        # LANGKAH 4: Regression Equation
        output.append("="*100)
        output.append("LANGKAH 4: PERSAMAAN REGRESI")
        output.append("="*100)
        output.append("")
        eq = f"Y = {self.beta[0]:.4f}"
        for i in range(len(self.var_names)):
            if self.beta[i+1] >= 0:
                eq += f" + {self.beta[i+1]:.4f}*{self.var_names[i]}"
            else:
                eq += f" - {abs(self.beta[i+1]):.4f}*{self.var_names[i]}"
        output.append(eq)
        output.append("")
        output.append("Interpretasi Koefisien:")
        output.append("-"*80)
        output.append(f"a (Intercept) = {self.beta[0]:.4f}")
        output.append(f"  Nilai prediksi Y ketika semua X = 0")
        output.append("")
        for i, name in enumerate(self.var_names):
            output.append(f"b{i+1} ({name}) = {self.beta[i+1]:.4f}")
            if self.beta[i+1] > 0:
                output.append(f"  Setiap kenaikan 1 unit {name}, {self.y_name} naik {abs(self.beta[i+1]):.4f} unit")
            else:
                output.append(f"  Setiap kenaikan 1 unit {name}, {self.y_name} turun {abs(self.beta[i+1]):.4f} unit")
            output.append(f"  (asumsi variabel lain konstan)")
            output.append("")
        output.append("")
        
        # LANGKAH 5: Predictions and Residuals
        output.append("="*100)
        output.append("LANGKAH 5: TABEL PREDIKSI DAN RESIDUAL")
        output.append("="*100)
        output.append("")
        
        Y_pred = self.results['Y_pred']
        residuals = self.results['residuals']
        
        output.append(f"{'No':>4} {self.var_names[0]:>12} {self.var_names[1] if k>1 else '':>12} {'Y Aktual':>12} {'Y Prediksi':>12} {'Residual':>12} {'Residual²':>12}")
        output.append("-"*100)
        for i in range(n):
            if k > 1:
                output.append(f"{i+1:>4} {self.X[i,0]:>12.2f} {self.X[i,1]:>12.2f} {self.Y[i]:>12.4f} {Y_pred[i]:>12.4f} {residuals[i]:>12.4f} {residuals[i]**2:>12.4f}")
            else:
                output.append(f"{i+1:>4} {self.X[i,0]:>12.2f} {'':>12} {self.Y[i]:>12.4f} {Y_pred[i]:>12.4f} {residuals[i]:>12.4f} {residuals[i]**2:>12.4f}")
        output.append("-"*100)
        output.append(f"{'TOTAL':>4} {'':>12} {'':>12} {np.sum(self.Y):>12.4f} {np.sum(Y_pred):>12.4f} {np.sum(residuals):>12.4f} {np.sum(residuals**2):>12.4f}")
        output.append("")
        output.append("")
        
        # LANGKAH 6: Sum of Squares
        output.append("="*100)
        output.append("LANGKAH 6: SUM OF SQUARES")
        output.append("="*100)
        output.append("")
        
        SST = self.results['SST']
        SSR = self.results['SSR']
        SSE = self.results['SSE']
        
        output.append("Rumus:")
        output.append("-"*80)
        output.append("")
        output.append("SST (Total Sum of Squares)      = sum (Yi - Y_mean)^2")
        output.append("  Mengukur total variasi dalam data Y")
        output.append("")
        output.append("SSE (Error Sum of Squares)      = sum (Yi - Y_pred)^2")
        output.append("  Mengukur variasi yang TIDAK dapat dijelaskan oleh model (residual)")
        output.append("")
        output.append("SSR (Regression Sum of Squares) = SST - SSE")
        output.append("  Mengukur variasi yang DAPAT dijelaskan oleh model")
        output.append("")
        output.append("Hubungan: SST = SSR + SSE")
        output.append("")
        output.append("")
        
        output.append("Hasil Perhitungan:")
        output.append("-"*80)
        mean_Y = np.mean(self.Y)
        output.append(f"SST = sum (Yi - {mean_Y:.4f})^2")
        output.append(f"SST = {SST:.4f}")
        output.append("")
        output.append(f"SSE = sum (Yi - Y_pred)^2")
        output.append(f"SSE = sum (Residual)^2")
        output.append(f"SSE = {SSE:.4f}")
        output.append("")
        output.append(f"SSR = SST - SSE")
        output.append(f"SSR = {SST:.4f} - {SSE:.4f}")
        output.append(f"SSR = {SSR:.4f}")
        output.append("")
        output.append("")
        
        output.append("Verifikasi:")
        output.append("-"*80)
        output.append(f"SST = SSR + SSE")
        output.append(f"{SST:.4f} = {SSR:.4f} + {SSE:.4f}")
        output.append(f"Selisih = {abs(SST - (SSR + SSE)):.6f} (seharusnya = 0)")
        output.append("")
        output.append("")
        
        # LANGKAH 7: R-squared
        output.append("="*100)
        output.append("LANGKAH 7: KOEFISIEN DETERMINASI (R²)")
        output.append("="*100)
        output.append("")
        
        R2 = self.results['R2']
        R2_adj = self.results['R2_adj']
        
        # Hitung dengan rumus
        sum_x1_y = self.calc_details['sum_x1_y']
        sum_x2_y = self.calc_details['sum_x2_y']
        sum_y_sq = self.calc_details['sum_y_sq']
        b1 = self.calc_details['b1']
        b2 = self.calc_details['b2']
        
        output.append("Rumus:")
        output.append("-"*80)
        output.append("      (b1 x sum_x1*y) + (b2 x sum_x2*y)")
        output.append("r² = ────────────────────────────────────")
        output.append("                  sum_y²")
        output.append("")
        output.append("Dimana sum_x*y dan sum_y² adalah nilai yang telah disesuaikan (deviasi dari mean)")
        output.append("")
        output.append("")
        
        output.append("Perhitungan:")
        output.append("-"*80)
        output.append(f"r² = (b1 x sum_x1*y) + (b2 x sum_x2*y) / sum_y²")
        output.append(f"r² = ({b1:.6f} x {sum_x1_y:.4f}) + ({b2:.6f} x {sum_x2_y:.4f}) / {sum_y_sq:.4f}")
        output.append(f"r² = {b1*sum_x1_y:.4f} + {b2*sum_x2_y:.4f} / {sum_y_sq:.4f}")
        output.append(f"r² = {b1*sum_x1_y + b2*sum_x2_y:.4f} / {sum_y_sq:.4f}")
        output.append(f"r² = {R2:.6f}")
        output.append(f"r² = {R2*100:.2f}%")
        output.append("")
        output.append("")
        
        # Koefisien Korelasi Ganda
        r_multiple = np.sqrt(R2)
        output.append("Koefisien Korelasi Ganda (r):")
        output.append("-"*80)
        output.append("r = sqrt(r²)")
        output.append(f"r = sqrt({R2:.6f})")
        output.append(f"r = {r_multiple:.6f}")
        output.append("")
        output.append(f"Korelasi antara {self.y_name} dengan variabel independen secara simultan adalah {r_multiple:.4f}")
        if r_multiple > 0.8:
            output.append("Tingkat korelasi: Sangat Kuat")
        elif r_multiple > 0.6:
            output.append("Tingkat korelasi: Kuat")
        elif r_multiple > 0.4:
            output.append("Tingkat korelasi: Sedang")
        else:
            output.append("Tingkat korelasi: Lemah")
        output.append("")
        output.append("")
        
        output.append("Adjusted R²:")
        output.append("-"*80)
        output.append("Adjusted R² = 1 - [(1-R²) x (n-1)/(n-k-1)]")
        output.append("")
        output.append(f"Adjusted R² = 1 - [(1-{R2:.6f}) x ({n}-1)/({n}-{k}-1)]")
        output.append(f"Adjusted R² = 1 - [{1-R2:.6f} x {(n-1)}/{(n-k-1)}]")
        output.append(f"Adjusted R² = {R2_adj:.6f} = {R2_adj*100:.2f}%")
        output.append("")
        
        output.append("Interpretasi:")
        output.append("-"*80)
        if R2 > 0.8:
            output.append("Model sangat baik (R² > 0.8)")
        elif R2 > 0.6:
            output.append("Model baik (R² > 0.6)")
        elif R2 > 0.4:
            output.append("Model cukup (R² > 0.4)")
        else:
            output.append("Model kurang baik (R² < 0.4)")
        output.append("")
        output.append(f"Model dapat menjelaskan {R2*100:.2f}% variasi dalam {self.y_name}")
        output.append(f"Sisanya {(1-R2)*100:.2f}% dijelaskan oleh faktor lain")
        output.append("")
        output.append("")
        
        # LANGKAH 8: Standard Error
        output.append("="*100)
        output.append("LANGKAH 8: STANDARD ERROR")
        output.append("="*100)
        output.append("")
        
        MSE = self.results['MSE']
        SE = self.results['SE']
        
        # Hitung dengan rumus
        sum_Y = self.calc_details['sum_Y']
        sum_X1_Y = self.calc_details['sum_X1_Y']
        sum_X2_Y = self.calc_details['sum_X2_Y']
        sum_Y_sq = self.calc_details['sum_Y_sq']
        a = self.calc_details['b0']
        b1 = self.calc_details['b1']
        b2 = self.calc_details['b2']
        
        output.append("Rumus:")
        output.append("-"*80)
        output.append("         ________________________________")
        output.append("        /  sum_Y² - (a x sum_Y) - (b1 x sum_X1Y) - (b2 x sum_X2Y)")
        output.append("Se = \\/   ──────────────────────────────────────────────────────")
        output.append("                              N - 3")
        output.append("")
        output.append("")
        
        SE_numerator = sum_Y_sq - (a * sum_Y) - (b1 * sum_X1_Y) - (b2 * sum_X2_Y)
        
        output.append("Perhitungan:")
        output.append("-"*80)
        output.append(f"Pembilang = sum_Y² - (a x sum_Y) - (b1 x sum_X1Y) - (b2 x sum_X2Y)")
        output.append(f"          = {sum_Y_sq:.4f} - ({a:.6f} x {sum_Y:.4f}) - ({b1:.6f} x {sum_X1_Y:.4f}) - ({b2:.6f} x {sum_X2_Y:.4f})")
        output.append(f"          = {sum_Y_sq:.4f} - {a*sum_Y:.4f} - {b1*sum_X1_Y:.4f} - {b2*sum_X2_Y:.4f}")
        output.append(f"          = {SE_numerator:.6f}")
        output.append("")
        output.append(f"Se = sqrt(Pembilang / (N-3))")
        output.append(f"Se = sqrt({SE_numerator:.6f} / ({n}-3))")
        output.append(f"Se = sqrt({SE_numerator/(n-3):.6f})")
        output.append(f"Se = {SE:.6f}")
        output.append("")
        output.append("")
        
        output.append("Interpretasi:")
        output.append("-"*80)
        output.append(f"Rata-rata penyimpangan nilai aktual dari prediksi adalah ± {SE:.4f}")
        output.append("")
        output.append("")
        
        # LANGKAH 9: ANOVA Table
        output.append("="*100)
        output.append("LANGKAH 9: TABEL ANOVA (ANALYSIS OF VARIANCE)")
        output.append("="*100)
        output.append("")
        
        F_stat = self.results['F_stat']
        df_reg = k
        df_res = n - k - 1
        df_total = n - 1
        MSR = SSR / df_reg
        
        # Ambil R2 dari hasil sebelumnya
        R2 = self.results['R2']
        
        output.append("Tabel ANOVA:")
        output.append("-"*80)
        output.append(f"{'Source':<20} {'df':>8} {'Sum of Squares':>18} {'Mean Square':>15} {'F-statistic':>15}")
        output.append("-"*80)
        output.append(f"{'Regression':<20} {df_reg:>8} {SSR:>18.4f} {MSR:>15.4f} {F_stat:>15.4f}")
        output.append(f"{'Residual':<20} {df_res:>8} {SSE:>18.4f} {MSE:>15.4f}")
        output.append(f"{'Total':<20} {df_total:>8} {SST:>18.4f}")
        output.append("")
        output.append("")
        
        output.append("Rumus F-hitung:")
        output.append("-"*80)
        output.append("         r²/k              r²(n-k-1)")
        output.append("F = ─────────────  =  ──────────────")
        output.append("    (1-r²)/(n-k-1)     k(1-r²)")
        output.append("")
        output.append("Dimana:")
        output.append("  r² = Koefisien Determinasi")
        output.append("  k  = Jumlah variabel independen")
        output.append("  n  = Jumlah observasi")
        output.append("")
        output.append("")
        
        output.append("Perhitungan F-hitung:")
        output.append("-"*80)
        output.append(f"F = [r²/(k)] / [(1-r²)/(n-k-1)]")
        output.append(f"F = [{R2:.6f}/{k}] / [(1-{R2:.6f})/({n}-{k}-1)]")
        output.append(f"F = [{R2/k:.6f}] / [{(1-R2)/(n-k-1):.6f}]")
        output.append(f"F = {F_stat:.4f}")
        output.append("")
        output.append("Atau dengan bentuk lain:")
        output.append(f"F = r²(n-k-1) / k(1-r²)")
        output.append(f"F = {R2:.6f} × ({n}-{k}-1) / [{k} × (1-{R2:.6f})]")
        output.append(f"F = {R2:.6f} × {n-k-1} / [{k} × {1-R2:.6f}]")
        output.append(f"F = {R2*(n-k-1):.6f} / {k*(1-R2):.6f}")
        output.append(f"F = {F_stat:.4f}")
        output.append("")
        output.append("")
        
        output.append("Uji Hipotesis:")
        output.append("-"*80)
        output.append("H0: b1 = b2 = 0 (model tidak signifikan)")
        output.append("H1: Minimal ada satu koefisien tidak sama dengan 0 (model signifikan)")
        output.append("")
        output.append(f"F-hitung = {F_stat:.4f}")
        output.append(f"F-tabel (alpha=0.05, df1={df_reg}, df2={df_res}) = 4.74")
        output.append("")
        if F_stat > 4.74:
            output.append(f"Kesimpulan: F-hitung ({F_stat:.4f}) > F-tabel (4.74)")
            output.append("Tolak H0. Model secara keseluruhan SIGNIFIKAN.")
        else:
            output.append(f"Kesimpulan: F-hitung ({F_stat:.4f}) < F-tabel (4.74)")
            output.append("Terima H0. Model secara keseluruhan TIDAK SIGNIFIKAN.")
        output.append("")
        output.append("")
        
        # LANGKAH 10: T-test
        output.append("="*100)
        output.append("LANGKAH 10: UJI T (SIGNIFIKANSI KOEFISIEN)")
        output.append("="*100)
        output.append("")
        
        output.append("Rumus Uji T:")
        output.append("-"*80)
        output.append("        bi")
        output.append("t = ──────────")
        output.append("     se(bi)")
        output.append("")
        output.append("Dimana:")
        output.append("  bi     = koefisien regresi (b0, b1, b2)")
        output.append("  se(bi) = standard error dari koefisien bi")
        output.append("")
        output.append("")
        
        output.append("Rumus Standard Error untuk setiap koefisien:")
        output.append("-"*80)
        sum_x1_sq = self.calc_details['sum_x1_sq']
        sum_x2_sq = self.calc_details['sum_x2_sq']
        
        output.append("               Se")
        output.append("se(b1) = ──────────────")
        output.append("         sqrt(sum_x1²)")
        output.append("")
        output.append("               Se")
        output.append("se(b2) = ──────────────")
        output.append("         sqrt(sum_x2²)")
        output.append("")
        output.append("se(a) = Se × sqrt[(1/n) + (mean_X1²/sum_x1²) + (mean_X2²/sum_x2²)]")
        output.append("")
        output.append("")
        
        output.append("Perhitungan Standard Error:")
        output.append("-"*80)
        mean_X1 = self.calc_details['mean_X1']
        mean_X2 = self.calc_details['mean_X2']
        
        output.append(f"se(b1) = Se / sqrt(sum_x1²)")
        output.append(f"se(b1) = {SE:.6f} / sqrt({sum_x1_sq:.4f})")
        output.append(f"se(b1) = {SE:.6f} / {np.sqrt(sum_x1_sq):.6f}")
        output.append(f"se(b1) = {self.results['se_beta'][1]:.6f}")
        output.append("")
        
        output.append(f"se(b2) = Se / sqrt(sum_x2²)")
        output.append(f"se(b2) = {SE:.6f} / sqrt({sum_x2_sq:.4f})")
        output.append(f"se(b2) = {SE:.6f} / {np.sqrt(sum_x2_sq):.6f}")
        output.append(f"se(b2) = {self.results['se_beta'][2]:.6f}")
        output.append("")
        
        output.append(f"se(a) = {SE:.6f} × sqrt[(1/{n}) + ({mean_X1:.4f}²/{sum_x1_sq:.4f}) + ({mean_X2:.4f}²/{sum_x2_sq:.4f})]")
        output.append(f"se(a) = {self.results['se_beta'][0]:.6f}")
        output.append("")
        output.append("")
        
        output.append("Perhitungan t-statistic:")
        output.append("-"*80)
        b0 = self.calc_details['b0']
        b1 = self.calc_details['b1']
        b2 = self.calc_details['b2']
        
        output.append(f"t(a)  = a / se(a)")
        output.append(f"t(a)  = {b0:.6f} / {self.results['se_beta'][0]:.6f}")
        output.append(f"t(a)  = {self.results['t_stat'][0]:.4f}")
        output.append("")
        
        output.append(f"t(b1) = b1 / se(b1)")
        output.append(f"t(b1) = {b1:.6f} / {self.results['se_beta'][1]:.6f}")
        output.append(f"t(b1) = {self.results['t_stat'][1]:.4f}")
        output.append("")
        
        output.append(f"t(b2) = b2 / se(b2)")
        output.append(f"t(b2) = {b2:.6f} / {self.results['se_beta'][2]:.6f}")
        output.append(f"t(b2) = {self.results['t_stat'][2]:.4f}")
        output.append("")
        output.append("")
        
        output.append("Ringkasan Hasil Uji T:")
        output.append("-"*80)
        output.append(f"{'Variabel':<20} {'Koefisien':>15} {'Std. Error':>15} {'t-stat':>12} {'|t-stat|':>12}")
        output.append("-"*80)
        output.append(f"{'Intercept':<20} {self.beta[0]:>15.6f} {self.results['se_beta'][0]:>15.6f} {self.results['t_stat'][0]:>12.4f} {abs(self.results['t_stat'][0]):>12.4f}")
        for i, name in enumerate(self.var_names):
            output.append(f"{name:<20} {self.beta[i+1]:>15.6f} {self.results['se_beta'][i+1]:>15.6f} {self.results['t_stat'][i+1]:>12.4f} {abs(self.results['t_stat'][i+1]):>12.4f}")
        output.append("")
        output.append("")
        
        output.append("Uji Hipotesis:")
        output.append("-"*80)
        output.append("H0: bi = 0 (koefisien tidak signifikan)")
        output.append("H1: bi ≠ 0 (koefisien signifikan)")
        output.append("")
        output.append(f"t-tabel (alpha=0.05, two-tailed, df={df_res}) = 2.306")
        output.append("")
        output.append("Kriteria: Jika |t-hitung| > t-tabel, maka tolak H0 (koefisien signifikan)")
        output.append("")
        output.append("")
        
        output.append("Kesimpulan:")
        output.append("-"*80)
        if abs(self.results['t_stat'][0]) > 2.306:
            output.append(f"Intercept: |{self.results['t_stat'][0]:.4f}| > 2.306 → SIGNIFIKAN")
        else:
            output.append(f"Intercept: |{self.results['t_stat'][0]:.4f}| < 2.306 → TIDAK SIGNIFIKAN")
        
        for i, name in enumerate(self.var_names):
            if abs(self.results['t_stat'][i+1]) > 2.306:
                output.append(f"{name}: |{self.results['t_stat'][i+1]:.4f}| > 2.306 → SIGNIFIKAN")
            else:
                output.append(f"{name}: |{self.results['t_stat'][i+1]:.4f}| < 2.306 → TIDAK SIGNIFIKAN")
        output.append("")
        output.append("")
        
        output.append("="*100)
        output.append(" "*42 + "SELESAI")
        output.append("="*100)
        
        # Display in text widget
        self.results_text.insert('1.0', '\n'.join(output))
        
    def update_visualization(self):
        """Update visualization plots"""
        if not self.results:
            return
        
        # Clear previous plots
        for widget in self.viz_canvas_frame.winfo_children():
            widget.destroy()
        
        viz_type = self.viz_type.get()
        
        if viz_type == 'scatter':
            fig = Figure(figsize=(10, 6))
            ax = fig.add_subplot(111)
            ax.scatter(self.Y, self.results['Y_pred'], alpha=0.6, s=100)
            ax.plot([self.Y.min(), self.Y.max()], [self.Y.min(), self.Y.max()], 'r--', lw=2)
            ax.set_xlabel(f'{self.y_name} (Aktual)', fontsize=12)
            ax.set_ylabel(f'{self.y_name} (Prediksi)', fontsize=12)
            ax.set_title('Scatter Plot: Aktual vs Prediksi', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
        elif viz_type == 'residual':
            fig = Figure(figsize=(10, 6))
            ax = fig.add_subplot(111)
            ax.scatter(self.results['Y_pred'], self.results['residuals'], alpha=0.6, s=100)
            ax.axhline(y=0, color='r', linestyle='--', lw=2)
            ax.set_xlabel('Nilai Prediksi', fontsize=12)
            ax.set_ylabel('Residual', fontsize=12)
            ax.set_title('Residual Plot', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
        elif viz_type == 'distribution':
            fig = Figure(figsize=(10, 6))
            ax = fig.add_subplot(111)
            ax.hist(self.results['residuals'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
            ax.set_xlabel('Residual', fontsize=12)
            ax.set_ylabel('Frekuensi', fontsize=12)
            ax.set_title('Distribusi Residual', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3, axis='y')
            
        elif viz_type == 'all':
            fig = Figure(figsize=(12, 10))
            
            # Scatter plot
            ax1 = fig.add_subplot(2, 2, 1)
            ax1.scatter(self.Y, self.results['Y_pred'], alpha=0.6, s=80)
            ax1.plot([self.Y.min(), self.Y.max()], [self.Y.min(), self.Y.max()], 'r--', lw=2)
            ax1.set_xlabel('Aktual')
            ax1.set_ylabel('Prediksi')
            ax1.set_title('Aktual vs Prediksi')
            ax1.grid(True, alpha=0.3)
            
            # Residual plot
            ax2 = fig.add_subplot(2, 2, 2)
            ax2.scatter(self.results['Y_pred'], self.results['residuals'], alpha=0.6, s=80)
            ax2.axhline(y=0, color='r', linestyle='--', lw=2)
            ax2.set_xlabel('Prediksi')
            ax2.set_ylabel('Residual')
            ax2.set_title('Residual Plot')
            ax2.grid(True, alpha=0.3)
            
            # Distribution
            ax3 = fig.add_subplot(2, 2, 3)
            ax3.hist(self.results['residuals'], bins=15, alpha=0.7, color='skyblue', edgecolor='black')
            ax3.set_xlabel('Residual')
            ax3.set_ylabel('Frekuensi')
            ax3.set_title('Distribusi Residual')
            ax3.grid(True, alpha=0.3, axis='y')
            
            # Q-Q plot
            ax4 = fig.add_subplot(2, 2, 4)
            from scipy import stats
            stats.probplot(self.results['residuals'], dist="norm", plot=ax4)
            ax4.set_title('Q-Q Plot')
            ax4.grid(True, alpha=0.3)
            
            fig.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.viz_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def setup_prediction_inputs(self):
        """Setup input fields for prediction"""
        # Clear previous inputs
        for widget in self.predict_inputs_frame.winfo_children():
            widget.destroy()
        
        tk.Label(
            self.predict_inputs_frame,
            text="Masukkan nilai variabel independen:",
            font=('Arial', 11, 'bold'),
            bg='white'
        ).grid(row=0, column=0, columnspan=2, pady=10)
        
        self.predict_entries = []
        for i, name in enumerate(self.var_names):
            tk.Label(
                self.predict_inputs_frame,
                text=f"{name}:",
                font=('Arial', 10),
                bg='white'
            ).grid(row=i+1, column=0, sticky='e', padx=10, pady=5)
            
            entry = tk.Entry(self.predict_inputs_frame, font=('Arial', 10), width=20)
            entry.grid(row=i+1, column=1, padx=10, pady=5)
            self.predict_entries.append(entry)
        
        tk.Button(
            self.predict_inputs_frame,
            text="Hitung Prediksi",
            command=self.predict_new,
            font=('Arial', 10, 'bold'),
            bg='#5b7fa6',
            fg='white',
            width=20
        ).grid(row=len(self.var_names)+1, column=0, columnspan=2, pady=15)
        
    def predict_new(self):
        """Predict with new data"""
        if self.beta is None:
            messagebox.showwarning("Perhatian", "Hitung regresi terlebih dahulu.")
            return
        
        try:
            # Get input values
            X_new = []
            for entry in self.predict_entries:
                value = float(entry.get())
                X_new.append(value)
            
            X_new = np.array([1] + X_new)
            Y_pred = X_new @ self.beta
            
            # Display result
            self.predict_result_text.delete('1.0', tk.END)
            
            output = []
            output.append("="*60)
            output.append("HASIL PREDIKSI")
            output.append("="*60)
            output.append("")
            output.append("Input:")
            for i, name in enumerate(self.var_names):
                output.append(f"  {name:<30} = {X_new[i+1]:.4f}")
            output.append("")
            output.append(f"Prediksi {self.y_name}:")
            output.append(f"  {Y_pred:.4f}")
            output.append("")
            output.append("Perhitungan:")
            calc = f"Y = {self.beta[0]:.4f}"
            for i in range(len(self.var_names)):
                calc += f" + ({self.beta[i+1]:.4f} * {X_new[i+1]:.4f})"
            output.append(f"  {calc}")
            output.append(f"  Y = {Y_pred:.4f}")
            output.append("")
            output.append("="*60)
            
            self.predict_result_text.insert('1.0', '\n'.join(output))
            
        except ValueError:
            messagebox.showerror("Error", "Masukkan nilai numerik yang valid!")
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
            
    def save_results(self):
        """Save results to file"""
        if not self.results:
            messagebox.showwarning("Perhatian", "Tidak ada hasil untuk disimpan.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.results_text.get('1.0', tk.END))
                messagebox.showinfo("Berhasil", f"Hasil disimpan ke:\n{filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan file: {str(e)}")
                
    def print_results(self):
        """Print results"""
        if not self.results:
            messagebox.showwarning("Perhatian", "Tidak ada hasil untuk dicetak.")
            return
        
        messagebox.showinfo("Print", "Gunakan tombol Simpan Hasil lalu print dari aplikasi text editor.")

def main():
    root = tk.Tk()
    app = MultipleLinearRegressionGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

