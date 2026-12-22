using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.IO;
using System.Windows.Forms;

namespace StickyNote
{
    static class Program
    {
        [STAThread]
        static void Main()
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new NoteForm());
        }
    }

    // 自訂 RichTextBox
    // 讓塗鴉繪製在文字上方
    public class DrawingRichTextBox : RichTextBox
    {
        private Bitmap drawingBitmap;

        public Bitmap DrawingBitmap
        {
            get { return drawingBitmap; }
            set
            {
                drawingBitmap = value;
                Invalidate();
            }
        }

        public DrawingRichTextBox()
        {
            BorderStyle = BorderStyle.None;
            DetectUrls = false;
            WordWrap = true;
            ScrollBars = RichTextBoxScrollBars.Vertical;
        }

        protected override void WndProc(ref Message m)
        {
            const int WM_PAINT = 0x000F;

            base.WndProc(ref m);

            if (m.Msg == WM_PAINT && drawingBitmap != null)
            {
                DrawOverlay();
            }
        }

        private void DrawOverlay()
        {
            if (!IsHandleCreated || drawingBitmap == null)
                return;

            using (Graphics g = Graphics.FromHwnd(Handle))
            {
                g.DrawImageUnscaled(drawingBitmap, 0, 0);
            }
        }

        public void RefreshDrawing()
        {
            Invalidate();
        }
    }

    public class NoteForm : Form
    {
        private DrawingRichTextBox txt;

        private Bitmap drawingBitmap;

        private bool drawingMode = false;
        private bool mouseDown = false;

        private Point lastPoint;

        private Color noteColor = Color.LightYellow;

        private string DataFolder
        {
            get
            {
                return Path.Combine(
                    Environment.GetFolderPath(
                        Environment.SpecialFolder.ApplicationData),
                    "StickyNote");
            }
        }

        private string TextFile
        {
            get
            {
                return Path.Combine(DataFolder, "note.txt");
            }
        }

        private string ImageFile
        {
            get
            {
                return Path.Combine(DataFolder, "drawing.png");
            }
        }

        private string ColorFile
        {
            get
            {
                return Path.Combine(DataFolder, "color.txt");
            }
        }

        public NoteForm()
        {
            Text = "StickyNote - Text Mode";

            Width = 350;
            Height = 350;

            StartPosition = FormStartPosition.CenterScreen;

            BackColor = noteColor;

            KeyPreview = true;

            txt = new DrawingRichTextBox();

            txt.Dock = DockStyle.Fill;

            txt.Font = new Font(
                "Microsoft JhengHei", 12);

            txt.BackColor = noteColor;
            txt.ForeColor = Color.Black;

            Controls.Add(txt);

            txt.MouseDown += Txt_MouseDown;
            txt.MouseMove += Txt_MouseMove;
            txt.MouseUp += Txt_MouseUp;

            txt.KeyDown += Txt_KeyDown;

            KeyDown += Form_KeyDown;

            Load += Form_Load;
            FormClosing += Form_Closing;
        }

        // 啟動時載入
        private void Form_Load(object sender, EventArgs e)
        {
            Directory.CreateDirectory(DataFolder);

            // 載入文字
            if (File.Exists(TextFile))
            {
                txt.Text = File.ReadAllText(TextFile);
            }

            // 載入背景色
            if (File.Exists(ColorFile))
            {
                int colorValue;

                if (int.TryParse(
                    File.ReadAllText(ColorFile),
                    out colorValue))
                {
                    noteColor = Color.FromArgb(colorValue);
                }
            }

            BackColor = noteColor;
            txt.BackColor = noteColor;

            // 建立透明畫布
            drawingBitmap = new Bitmap(
                txt.ClientSize.Width,
                txt.ClientSize.Height,
                PixelFormat.Format32bppArgb);

            // 載入塗鴉
            if (File.Exists(ImageFile))
            {
                using (Bitmap bmp = new Bitmap(ImageFile))
                {
                    using (Graphics g =
                        Graphics.FromImage(drawingBitmap))
                    {
                        g.DrawImageUnscaled(bmp, 0, 0);
                    }
                }
            }

            txt.DrawingBitmap = drawingBitmap;

            UpdateMode();
        }

        // 關閉時儲存
        private void Form_Closing(
            object sender,
            FormClosingEventArgs e)
        {
            try
            {
                Directory.CreateDirectory(DataFolder);

                File.WriteAllText(TextFile, txt.Text);

                File.WriteAllText(
                    ColorFile,
                    noteColor.ToArgb().ToString());

                if (drawingBitmap != null)
                {
                    drawingBitmap.Save(
                        ImageFile,
                        ImageFormat.Png);
                }
            }
            catch (Exception ex)
            {
                MessageBox.Show(
                    "儲存失敗：" + ex.Message);
            }
            finally
            {
                txt.DrawingBitmap = null;

                if (drawingBitmap != null)
                {
                    drawingBitmap.Dispose();
                    drawingBitmap = null;
                }
            }
        }

        // F2 / F3
        private void Form_KeyDown(
            object sender,
            KeyEventArgs e)
        {
            ProcessShortcut(e);
        }

        private void Txt_KeyDown(
            object sender,
            KeyEventArgs e)
        {
            ProcessShortcut(e);
        }

        private void ProcessShortcut(KeyEventArgs e)
        {
            if (e.KeyCode == Keys.F2)
            {
                drawingMode = !drawingMode;

                UpdateMode();

                e.Handled = true;
                e.SuppressKeyPress = true;
            }
            else if (e.KeyCode == Keys.F3)
            {
                ChangeColor();

                e.Handled = true;
                e.SuppressKeyPress = true;
            }
        }

        private void UpdateMode()
        {
            if (drawingMode)
            {
                Text = "StickyNote - Drawing Mode";

                txt.ReadOnly = true;
                txt.Cursor = Cursors.Cross;
            }
            else
            {
                Text = "StickyNote - Text Mode";

                txt.ReadOnly = false;
                txt.Cursor = Cursors.IBeam;
            }

            txt.RefreshDrawing();
        }

        // 切換背景色
        private void ChangeColor()
        {
            if (noteColor == Color.LightYellow)
            {
                noteColor = Color.LightGreen;
            }
            else if (noteColor == Color.LightGreen)
            {
                noteColor = Color.LightBlue;
            }
            else if (noteColor == Color.LightBlue)
            {
                noteColor = Color.LightPink;
            }
            else
            {
                noteColor = Color.LightYellow;
            }

            BackColor = noteColor;
            txt.BackColor = noteColor;

            txt.RefreshDrawing();
        }

        // 開始畫圖
        private void Txt_MouseDown(
            object sender,
            MouseEventArgs e)
        {
            if (!drawingMode)
                return;

            if (e.Button != MouseButtons.Left)
                return;

            mouseDown = true;
            lastPoint = e.Location;

            // 畫一個點
            using (Graphics g =
                Graphics.FromImage(drawingBitmap))
            {
                using (Brush brush =
                    new SolidBrush(Color.Black))
                {
                    g.FillEllipse(
                        brush,
                        e.X - 1,
                        e.Y - 1,
                        3,
                        3);
                }
            }

            txt.RefreshDrawing();
        }

        // 滑鼠移動時畫線
        private void Txt_MouseMove(
            object sender,
            MouseEventArgs e)
        {
            if (!drawingMode || !mouseDown)
                return;

            using (Graphics g =
                Graphics.FromImage(drawingBitmap))
            {
                g.SmoothingMode =
                    SmoothingMode.AntiAlias;

                using (Pen pen =
                    new Pen(Color.Black, 2))
                {
                    pen.StartCap = LineCap.Round;
                    pen.EndCap = LineCap.Round;

                    g.DrawLine(
                        pen,
                        lastPoint,
                        e.Location);
                }
            }

            lastPoint = e.Location;

            txt.RefreshDrawing();
        }

        // 結束畫圖
        private void Txt_MouseUp(
            object sender,
            MouseEventArgs e)
        {
            mouseDown = false;
        }
    }
}