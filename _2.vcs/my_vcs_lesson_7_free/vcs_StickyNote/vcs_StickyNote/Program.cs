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

    public class NoteForm : Form
    {
        private TextBox txt;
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

            txt = new TextBox();

            txt.Multiline = true;
            txt.Dock = DockStyle.Fill;
            txt.ScrollBars = ScrollBars.Both;
            txt.BorderStyle = BorderStyle.None;
            txt.Font = new Font("Microsoft JhengHei", 10);
            txt.BackColor = Color.LightYellow;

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
                drawingBitmap = new Bitmap(ImageFile);
            }
            else
            {
                drawingBitmap =
                    new Bitmap(
                        this.ClientSize.Width,
                        this.ClientSize.Height);
            }
        }

        void Form_Closing(object sender, FormClosingEventArgs e)
        {
            File.WriteAllText(TextFile, txt.Text);

            if (drawingBitmap != null)
            {
                drawingBitmap.Save(
                    ImageFile,
                    System.Drawing.Imaging.ImageFormat.Png);
            }
        }

        void Form_KeyDown(object sender, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.F2)
            {
                drawingMode = !drawingMode;

                this.Text =
                    drawingMode ?
                    "Sticky Note (Drawing)" :
                    "Sticky Note (Text)";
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
            }
        }

        void Form_Paint(object sender, PaintEventArgs e)
        {
            if (drawingBitmap != null)
            {
                e.Graphics.DrawImage(
                    drawingBitmap,
                    0,
                    0);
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

            using (Graphics g =
                Graphics.FromImage(drawingBitmap))
            {
                g.DrawLine(
                    Pens.Black,
                    lastPoint,
                    e.Location);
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
