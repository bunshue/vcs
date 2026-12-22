using System;
using System.Drawing;
using System.IO;
using System.Windows.Forms;

namespace StickyNotePrototype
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

        string TextFile
        {
            get
            {
                return Path.Combine(Application.StartupPath, "note.txt");
            }
        }

        string ImageFile
        {
            get
            {
                return Path.Combine(Application.StartupPath, "drawing.png");
            }
        }

        public NoteForm()
        {
            this.Text = "Sticky Note";
            this.Width = 300;
            this.Height = 300;
            this.BackColor = Color.LightYellow;
            this.KeyPreview = true;

            txt = new DrawingRichTextBox();

            txt.Dock = DockStyle.Fill;
            txt.BorderStyle = BorderStyle.None;
            txt.Font = new Font("Microsoft JhengHei", 10);
            txt.BackColor = Color.LightYellow;

            txt.ScrollBars = RichTextBoxScrollBars.Both;
            txt.WordWrap = true;
            txt.DetectUrls = false;

            this.Controls.Add(txt);

            this.Load += Form_Load;
            this.FormClosing += Form_Closing;

            this.MouseDown += Form_MouseDown;
            this.MouseMove += Form_MouseMove;
            this.MouseUp += Form_MouseUp;
            this.Paint += Form_Paint;
            this.KeyDown += Form_KeyDown;
        }

        void Form_Load(object sender, EventArgs e)
        {
            if (File.Exists(TextFile))
            {
                txt.Text = File.ReadAllText(TextFile);
            }

            if (File.Exists(ImageFile))
            {
                //old drawingBitmap = new Bitmap(ImageFile);
                //這樣會建立一份獨立的 Bitmap，並釋放原本載入圖片的物件。
                using (Bitmap bmp = new Bitmap(ImageFile))
                {
                    drawingBitmap = new Bitmap(bmp);
                }
            }
            else
            {
                drawingBitmap = new Bitmap(this.ClientSize.Width, this.ClientSize.Height);
            }
        }

        void Form_Closing(object sender, FormClosingEventArgs e)
        {
            File.WriteAllText(TextFile, txt.Text);

            if (drawingBitmap != null)
            {
                drawingBitmap.Save(ImageFile, System.Drawing.Imaging.ImageFormat.Png);

                drawingBitmap.Dispose();
                drawingBitmap = null;
            }
        }

        void Form_KeyDown(object sender, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.F2)
            {
                drawingMode = !drawingMode;

                // 畫圖模式時隱藏 TextBox
                txt.Visible = !drawingMode;

                this.Text = drawingMode ? "Sticky Note (Drawing)" : "Sticky Note (Text)";

                this.Invalidate();

                e.Handled = true;
            }

            if (e.KeyCode == Keys.F3)
            {
                if (this.BackColor == Color.LightYellow)
                {
                    this.BackColor = Color.LightGreen;
                }
                else if (this.BackColor == Color.LightGreen)
                {
                    this.BackColor = Color.LightBlue;
                }
                else
                {
                    this.BackColor = Color.LightYellow;
                }

                txt.BackColor = this.BackColor;
                this.Invalidate();

                e.Handled = true;
            }
        }

        void Form_Paint(object sender, PaintEventArgs e)
        {
            if (drawingBitmap != null)
            {
                e.Graphics.DrawImage(drawingBitmap, 0, 0);
            }

            if (drawingMode)
            {
                Rectangle rect = new Rectangle(0, 0, this.ClientSize.Width, this.ClientSize.Height);

                TextRenderer.DrawText(
                    e.Graphics,
                    txt.Text,
                    txt.Font,
                    rect,
                    Color.Black,
                    TextFormatFlags.WordBreak |
                    TextFormatFlags.TextBoxControl);
            }
        }

        void Form_MouseDown(object sender, MouseEventArgs e)
        {
            if (!drawingMode)
                return;

            mouseDown = true;
            lastPoint = e.Location;
        }

        void Form_MouseMove(object sender, MouseEventArgs e)
        {
            if (!drawingMode)
                return;

            if (!mouseDown)
                return;

            using (Graphics g = Graphics.FromImage(drawingBitmap))
            {
                g.DrawLine(Pens.Black, lastPoint, e.Location);
            }

            lastPoint = e.Location;

            this.Invalidate();
        }

        void Form_MouseUp(object sender, MouseEventArgs e)
        {
            mouseDown = false;
        }
    }
}
