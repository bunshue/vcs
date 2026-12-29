using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Windows.Forms;

using System.IO;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;

namespace vcs_StickyNote
{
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

    public partial class NoteForm : Form
    {
        private ContextMenuStrip menu;
        private DrawingRichTextBox txt;

        private Bitmap drawingBitmap;

        private bool drawingMode = false;
        private bool mouseDown = false;
        private bool deleteNote = false;  // 是否刪除此便條紙
        private bool noteVisible = true;
        private bool applicationExiting = false;
        private Point lastPoint;
        private Color noteColor = Color.LightYellow;

        private int noteID;

        public int NoteID
        {
            get { return noteID; }
        }

        private string DataFolder
        {
            get
            {
                //return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "StickyNote");
                //return Application.StartupPath;

                //string root = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "StickyNote");
                string root = Path.Combine(Application.StartupPath, "StickyNote");

                return Path.Combine(root, "Note" + noteID.ToString("D4"));

            }
        }

        private string WindowFile
        {
            get
            {
                return Path.Combine(DataFolder, "window.ini");
            }
        }

        private string TextFile
        {
            get
            {
                return Path.Combine(DataFolder, "note.rtf");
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

        public string NoteTitle
        {
            get
            {
                if (txt.Lines.Length == 0)
                    return "便條紙 " + noteID;

                string title = txt.Lines[0].Trim();

                if (title.Length == 0)
                    return "便條紙 " + noteID;

                return title;
            }
        }

        public NoteForm(int id)
        {
            InitializeComponent();

            noteID = id;

            // 這樣每張便條紙都有自己的 ID。
        }

        // 啟動時載入
        private void NoteForm_Load(object sender, EventArgs e)
        {
            this.Text = "Sticky Note (Text)";
            this.Width = 350;
            this.Height = 350;
            StartPosition = FormStartPosition.CenterScreen;
            this.BackColor = noteColor;
            this.KeyPreview = true;
            txt = new DrawingRichTextBox();
            txt.Dock = DockStyle.Fill;
            txt.BorderStyle = BorderStyle.None;
            txt.Font = new Font("Microsoft JhengHei", 10);
            txt.BackColor = noteColor;

            txt.ScrollBars = RichTextBoxScrollBars.Both;
            txt.WordWrap = true;
            txt.DetectUrls = false;

            this.Controls.Add(txt);

            this.MouseDown += Form_MouseDown;
            this.MouseMove += Form_MouseMove;
            this.MouseUp += Form_MouseUp;

            this.Paint += Form_Paint;  //或許 舊法是必要的
            this.KeyDown += Form_KeyDown;

            this.FormClosing += Form_Closing;
            this.FormClosed += NoteForm_FormClosed;

            //限制便條紙大小
            this.FormBorderStyle = FormBorderStyle.FixedSingle;
            this.MaximizeBox = false;

            txt.TextChanged += delegate
            {
                //this.Text = NoteTitle;
                UpdateMode();
            };

            /*
            txt.ForeColor = Color.Black;
            this.Controls.Add(txt);
            txt.MouseDown += Form_MouseDown;
            txt.MouseMove += Form_MouseMove;
            txt.MouseUp += Form_MouseUp;
            txt.KeyDown += Form_KeyDown;
            */

            //為 RichTextBox 加上滑鼠右鍵選單
            CreateRightClickMenu();

            /* same
            menu = new ContextMenuStrip();

            menu.Items.Add("復原", null, delegate
            {
                if (txt.CanUndo)
                    txt.Undo();
            });

            menu.Items.Add(new ToolStripSeparator());

            menu.Items.Add("剪下", null, delegate
            {
                txt.Cut();
            });

            menu.Items.Add("複製", null, delegate
            {
                txt.Copy();
            });

            menu.Items.Add("貼上", null, delegate
            {
                txt.Paste();
            });

            menu.Items.Add("刪除", null, delegate
            {
                txt.SelectedText = "";
            });

            menu.Items.Add(new ToolStripSeparator());

            menu.Items.Add("全選", null, delegate
            {
                txt.SelectAll();
            });

            txt.ContextMenuStrip = menu;
            */

            Directory.CreateDirectory(DataFolder);

            LoadWindowSettings();
            noteVisible = true;
            SaveWindowSettings();

            // 載入文字
            if (File.Exists(TextFile))
            {
                txt.LoadFile(TextFile, RichTextBoxStreamType.RichText);
            }

            if (txt.TextLength == 0)
            {
                txt.Text = "便條紙 " + noteID +
                    Environment.NewLine;
            }

            // 載入背景色
            if (File.Exists(ColorFile))
            {
                int colorValue;

                if (int.TryParse(File.ReadAllText(ColorFile), out colorValue))
                {
                    noteColor = Color.FromArgb(colorValue);
                }
            }

            BackColor = noteColor;
            txt.BackColor = noteColor;

            // 建立透明畫布
            drawingBitmap = new Bitmap(txt.ClientSize.Width, txt.ClientSize.Height, PixelFormat.Format32bppArgb);

            // 載入塗鴉
            if (File.Exists(ImageFile))
            {
                //old drawingBitmap = new Bitmap(ImageFile);
                //這樣會建立一份獨立的 Bitmap，並釋放原本載入圖片的物件。
                using (Bitmap bmp = new Bitmap(ImageFile))
                {
                    using (Graphics g = Graphics.FromImage(drawingBitmap))
                    {
                        g.DrawImageUnscaled(bmp, 0, 0);
                    }
                }
            }

            txt.DrawingBitmap = drawingBitmap;

            UpdateMode();
            //txt.Text += DataFolder + "\n";

        }

        private void CreateRightClickMenu()
        {
            menu = new ContextMenuStrip();

            ToolStripMenuItem undo = new ToolStripMenuItem("復原");
            ToolStripMenuItem redo = new ToolStripMenuItem("重做");

            ToolStripMenuItem cut = new ToolStripMenuItem("剪下");
            ToolStripMenuItem copy = new ToolStripMenuItem("複製");
            ToolStripMenuItem paste = new ToolStripMenuItem("貼上");
            ToolStripMenuItem delete = new ToolStripMenuItem("刪除");
            ToolStripMenuItem selectAll = new ToolStripMenuItem("全選");

            undo.Click += delegate
            {
                if (txt.CanUndo)
                    txt.Undo();
            };

            redo.Click += delegate
            {
                if (txt.CanRedo)
                    txt.Redo();
            };

            cut.Click += delegate
            {
                txt.Cut();
            };

            copy.Click += delegate
            {
                txt.Copy();
            };

            paste.Click += delegate
            {
                txt.Paste();
            };

            delete.Click += delegate
            {
                txt.SelectedText = "";
            };

            selectAll.Click += delegate
            {
                txt.SelectAll();
            };

            menu.Items.Add(undo);
            menu.Items.Add(redo);

            menu.Items.Add(new ToolStripSeparator());

            menu.Items.Add(cut);
            menu.Items.Add(copy);
            menu.Items.Add(paste);
            menu.Items.Add(delete);

            menu.Items.Add(new ToolStripSeparator());

            menu.Items.Add(selectAll);

            menu.Items.Add(new ToolStripSeparator());

            ToolStripMenuItem alarmMenu = new ToolStripMenuItem("提醒");

            menu.Items.Add(alarmMenu);

            alarmMenu.DropDownItems.Add(
                "設定／修改提醒",
                null,
                delegate
                {
                    SetAlarm();
                });

            ToolStripMenuItem cancelAlarm =
                new ToolStripMenuItem("取消提醒");

            alarmMenu.DropDownItems.Add(cancelAlarm);

            cancelAlarm.Click += delegate
            {
                CancelAlarm();
            };

            alarmMenu.DropDownOpening += delegate
            {
                cancelAlarm.Enabled =
                    AlarmManager.GetAlarm(noteID).HasValue;
            };

            menu.Items.Add(new ToolStripSeparator());

            menu.Items.Add(
                "刪除這張便條紙",
                null,
                delegate
                {
                    DeleteCurrentNote();
                });

            // 每次開啟選單時更新狀態
            menu.Opening += delegate
            {
                undo.Enabled = txt.CanUndo;
                redo.Enabled = txt.CanRedo;

                cut.Enabled = txt.SelectionLength > 0;
                copy.Enabled = txt.SelectionLength > 0;

                paste.Enabled = Clipboard.ContainsText();

                delete.Enabled = txt.SelectionLength > 0;

                selectAll.Enabled = txt.TextLength > 0;
            };

            txt.ContextMenuStrip = menu;
        }

        // 關閉時儲存
        private void Form_Closing(object sender, FormClosingEventArgs e)
        {
            if (deleteNote)
            {
                // 刪除模式：不儲存
                return;
            }

            if (!applicationExiting)
            {
                noteVisible = false;
            }

            try
            {
                Directory.CreateDirectory(DataFolder);

                SaveWindowSettings();
                txt.SaveFile(TextFile, RichTextBoxStreamType.RichText);
                File.WriteAllText(ColorFile, noteColor.ToArgb().ToString());

                if (drawingBitmap != null)
                {
                    drawingBitmap.Save(ImageFile, ImageFormat.Png);
                    drawingBitmap.Dispose();
                    drawingBitmap = null;
                }
            }
            catch (Exception ex)
            {
                MessageBox.Show("儲存失敗：" + ex.Message);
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

        private void NoteForm_FormClosed(object sender, FormClosedEventArgs e)
        {
            if (!deleteNote)
                return;

            try
            {
                // 釋放 Bitmap
                txt.DrawingBitmap = null;

                if (drawingBitmap != null)
                {
                    drawingBitmap.Dispose();
                    drawingBitmap = null;
                }

                // 刪除整張便條紙的資料夾
                if (Directory.Exists(DataFolder))
                {
                    Directory.Delete(DataFolder, true);
                }
            }
            catch (Exception ex)
            {
                MessageBox.Show("刪除便條紙資料失敗：\n" + ex.Message);
            }
        }

        // F2 / F3
        private void Form_KeyDown(object sender, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.F2)
            {
                drawingMode = !drawingMode;

                UpdateMode();

                // 還不能砍掉
                // 畫圖模式時隱藏 TextBox
                txt.Visible = !drawingMode;
                this.Text = drawingMode ? "Sticky Note (Drawing)" : "Sticky Note (Text)";
                this.Invalidate();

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

        private void Form_Paint(object sender, PaintEventArgs e)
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
        /* old
        private void UpdateMode()
        {
            txt.ContextMenuStrip = drawingMode ? null : menu;
            this.Text = NoteTitle + (drawingMode ? " [塗鴉]" : " [文字]");
            if (drawingMode)
            {
                //Text = "StickyNote - Drawing Mode";
                txt.ReadOnly = true;
                txt.Cursor = Cursors.Cross;
            }
            else
            {
                //Text = "StickyNote - Text Mode";
                txt.ReadOnly = false;
                txt.Cursor = Cursors.IBeam;
            }
            txt.RefreshDrawing();
        }
        */

        //改 public 因為別人會呼叫
        public void UpdateMode()
        {
            txt.ReadOnly = drawingMode;

            txt.Cursor = drawingMode ? Cursors.Cross : Cursors.IBeam;

            string title = NoteTitle;

            DateTime? alarm = AlarmManager.GetAlarm(noteID);

            if (alarm.HasValue)
            {
                title += " [提醒 " + alarm.Value.ToString("MM/dd HH:mm") + "]";
            }

            title += drawingMode ? " [塗鴉]" : " [文字]";

            this.Text = title;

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
        private void Form_MouseDown(object sender, MouseEventArgs e)
        {
            if (!drawingMode)
                return;

            if (e.Button != MouseButtons.Left)
                return;

            mouseDown = true;
            lastPoint = e.Location;

            // 畫一個點
            using (Graphics g = Graphics.FromImage(drawingBitmap))
            {
                using (Brush brush = new SolidBrush(Color.Black))
                {
                    g.FillEllipse(brush, e.X - 1, e.Y - 1, 3, 3);
                }
            }

            txt.RefreshDrawing();
        }

        // 滑鼠移動時畫線
        private void Form_MouseMove(object sender, MouseEventArgs e)
        {
            if (!drawingMode)
                return;

            if (!mouseDown)
                return;

            using (Graphics g = Graphics.FromImage(drawingBitmap))
            {
                g.SmoothingMode = SmoothingMode.AntiAlias;

                using (Pen pen = new Pen(Color.Black, 2))
                {
                    pen.StartCap = LineCap.Round;
                    pen.EndCap = LineCap.Round;

                    g.DrawLine(pen, lastPoint, e.Location);
                }
            }

            lastPoint = e.Location;

            this.Invalidate();
            //txt.RefreshDrawing();
        }

        // 結束畫圖
        private void Form_MouseUp(object sender, MouseEventArgs e)
        {
            mouseDown = false;
        }

        private void LoadWindowSettings()
        {
            if (!File.Exists(WindowFile))
                return;

            string[] lines = File.ReadAllLines(WindowFile);

            int left = this.Left;
            int top = this.Top;
            int width = this.Width;
            int height = this.Height;

            foreach (string line in lines)
            {
                string[] parts = line.Split('=');

                if (parts.Length != 2)
                    continue;

                string key = parts[0].Trim();
                string valueText = parts[1].Trim();

                if (key == "Visible")
                {
                    bool visible;

                    if (bool.TryParse(valueText, out visible))
                        noteVisible = visible;

                    continue;
                }

                int value;

                if (!int.TryParse(valueText, out value))
                    continue;

                switch (key)
                {
                    case "Left":
                        left = value;
                        break;

                    case "Top":
                        top = value;
                        break;

                    case "Width":
                        width = value;
                        break;

                    case "Height":
                        height = value;
                        break;
                }
            }

            this.StartPosition = FormStartPosition.Manual;

            this.SetBounds(left, top, width, height);
        }

        private void SaveWindowSettings()
        {
            Rectangle bounds = this.WindowState == FormWindowState.Normal
                ? this.Bounds
                : this.RestoreBounds;

            string[] lines = new string[]
            {
                "Left=" + bounds.Left,
                "Top=" + bounds.Top,
                "Width=" + bounds.Width,
                "Height=" + bounds.Height,
                "Visible=" + noteVisible.ToString()
            };
            Directory.CreateDirectory(DataFolder);
            File.WriteAllLines(WindowFile, lines);
        }

        private void DeleteCurrentNote()
        {
            /* 不用問了, 直接刪除
            DialogResult result = MessageBox.Show(
                "確定要刪除這張便條紙嗎？\n\n" +
                "這個動作會刪除所有文字、塗鴉及設定資料。",
                "刪除便條紙",
                MessageBoxButtons.YesNo,
                MessageBoxIcon.Warning);

            if (result != DialogResult.Yes)
                return;
            */

            deleteNote = true;

            this.Close();
        }

        public void CloseForApplicationExit()
        {
            applicationExiting = true;

            noteVisible = true;

            this.Close();
        }

        private void SetAlarm()
        {
            DateTime? current = AlarmManager.GetAlarm(noteID);

            using (AlarmForm form = new AlarmForm(current))
            {
                if (form.ShowDialog(this) == DialogResult.OK)
                {
                    AlarmManager.SetAlarm(noteID, form.AlarmTime);

                    UpdateMode();
                }
            }
        }

        private void CancelAlarm()
        {
            AlarmManager.CancelAlarm(noteID);

            UpdateMode();
        }

    }
}

//6060
//richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
//------------------------------------------------------------  # 60個
//3030
//richTextBox1.Text += "------------------------------\n";  // 30個
//------------------------------  # 30個

