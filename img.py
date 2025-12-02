import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageOps
import os

class ImageProcessorApp:
    def __init__(self, master):
        self.master = master
        master.title("簡易画像処理ツール")

        self.current_image = None
        self.tk_image = None
        self.file_path = None

        # --- GUIコンポーネントの作成 ---

        # 1. 画像表示用のキャンバス（Canvas）
        self.canvas = tk.Canvas(master, width=500, height=400, bg="lightgray")
        self.canvas.pack(pady=10)

        # 2. フレーム（ボタンを配置するコンテナ）
        button_frame = tk.Frame(master)
        button_frame.pack(pady=10)

        # 3. ボタン
        self.open_button = tk.Button(button_frame, text="画像を開く", command=self.open_image)
        self.open_button.pack(side=tk.LEFT, padx=10)

        self.grayscale_button = tk.Button(button_frame, text="グレースケールに変換", command=self.convert_to_grayscale, state=tk.DISABLED)
        self.grayscale_button.pack(side=tk.LEFT, padx=10)

        self.save_button = tk.Button(button_frame, text="画像を保存", command=self.save_image, state=tk.DISABLED)
        self.save_button.pack(side=tk.LEFT, padx=10)

        # 4. ステータスメッセージ
        self.status_label = tk.Label(master, text="画像を開いてください", fg="blue")
        self.status_label.pack(pady=5)

    ## --- メソッド（機能） ---

    def open_image(self):
        """画像ファイルを開き、GUIに表示する"""
        self.file_path = filedialog.askopenfilename(
            defaultextension=".png",
            filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp"), ("All files", "*.*")]
        )
        if self.file_path:
            try:
                # PILで画像を開く
                self.current_image = Image.open(self.file_path)
                self.display_image(self.current_image)

                # ボタンの状態を更新
                self.grayscale_button.config(state=tk.NORMAL)
                self.save_button.config(state=tk.NORMAL)
                self.status_label.config(text=f"画像: {os.path.basename(self.file_path)} を開きました", fg="green")
            except Exception as e:
                self.status_label.config(text=f"エラー: 画像を開けませんでした ({e})", fg="red")
                self.current_image = None
                self.grayscale_button.config(state=tk.DISABLED)
                self.save_button.config(state=tk.DISABLED)

    def display_image(self, img):
        """画像をリサイズしてキャンバスに表示する"""
        # キャンバスのサイズに合わせて画像をリサイズ
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        # 縦横比を維持したままリサイズ
        resized_img = img.copy()
        resized_img.thumbnail((canvas_width, canvas_height))

        # Tkinterで表示するためにImageTk形式に変換
        self.tk_image = ImageTk.PhotoImage(resized_img)

        # キャンバス上の既存の画像を削除し、新しい画像を表示
        self.canvas.delete("all")
        self.canvas.create_image(canvas_width // 2, canvas_height // 2, image=self.tk_image, anchor=tk.CENTER)
        
    def convert_to_grayscale(self):
        """現在の画像をグレースケールに変換し、表示を更新する"""
        if self.current_image:
            try:
                # PillowのImageOpsでグレースケールに変換
                grayscale_img = ImageOps.grayscale(self.current_image)
                self.current_image = grayscale_img  # 処理後の画像を現在の画像として保持
                self.display_image(self.current_image)
                self.status_label.config(text="画像をグレースケールに変換しました", fg="green")
            except Exception as e:
                self.status_label.config(text=f"エラー: グレースケール変換に失敗しました ({e})", fg="red")

    def save_image(self):
        """現在の処理済み画像をファイルとして保存する"""
        if self.current_image:
            # 保存先のファイルパスを選択
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG file", "*.png"), ("JPEG file", "*.jpg;*.jpeg"), ("All files", "*.*")]
            )
            if save_path:
                try:
                    self.current_image.save(save_path)
                    self.status_label.config(text=f"画像を {os.path.basename(save_path)} として保存しました", fg="green")
                except Exception as e:
                    self.status_label.config(text=f"エラー: 画像の保存に失敗しました ({e})", fg="red")

# --- アプリの実行 ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessorApp(root)
    # キャンバスサイズが確定した後で一度表示を更新（初期表示）
    root.update() 
    app.display_image(Image.new('RGB', (500, 400), color = 'gray')) # 初期画像（灰色）を表示
    root.mainloop()

    