using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Windows.Forms;

using System.IO;

namespace vcs_StickyNote
{
    public partial class Form1 : Form
    {
        private List<NoteForm> openedNotes = new List<NoteForm>();
        private bool dragging = false;
        private bool moved = false;

        private Point mouseStart;
        private Point formStart;

        private int noteCount = 0;

        public Form1()
        {
            InitializeComponent();
        }

        private void Form1_Load(object sender, EventArgs e)
        {
            // Form1 視窗設定
            int W = 64;
            int H = 64;
            this.FormBorderStyle = FormBorderStyle.None;
            this.ClientSize = new Size(W, H);
            this.StartPosition = FormStartPosition.Manual;

            this.Location = new Point(100, 100);
            this.TopMost = true;
            this.ShowInTaskbar = false;
            this.BackColor = Color.Gold;

            // Form 接收滑鼠事件
            this.MouseDown += Icon_MouseDown;
            this.MouseMove += Icon_MouseMove;
            this.MouseUp += Icon_MouseUp;
            this.Shown += IconForm_Shown;
            this.FormClosing += IconForm_FormClosing;

            // 右鍵選單
            ContextMenuStrip menu = new ContextMenuStrip();

            menu.Items.Add(
                "新增便條紙",
                null,
                delegate
                {
                    CreateNote();
                });

            menu.Items.Add(
                "離開",
                null,
                delegate
                {
                    this.Close();
                });

            this.ContextMenuStrip = menu;

            ToolStripMenuItem oldNotes = new ToolStripMenuItem("開啟舊便條紙");

            menu.Items.Add(oldNotes);

            oldNotes.DropDownOpening += delegate
            {
                oldNotes.DropDownItems.Clear();

                // 開啟全部
                oldNotes.DropDownItems.Add(
                    "開啟全部",
                    null,
                    delegate
                    {
                        OpenAllNotes();
                    });

                oldNotes.DropDownItems.Add(
                    new ToolStripSeparator());

                if (!Directory.Exists(RootFolder))
                    return;

                string[] folders = Directory.GetDirectories(RootFolder, "Note*");

                //這樣每次打開選單，都會重新掃描資料夾。
                foreach (string folder in folders)
                {
                    string name = Path.GetFileName(folder);

                    int id;

                    if (!name.StartsWith("Note") || !int.TryParse(name.Substring(4), out id))
                        continue;

                    // 只列出目前已關閉的便條紙
                    if (GetSavedVisible(id))
                        continue;

                    int noteID = id;

                    string title = GetNoteTitle(noteID);

                    oldNotes.DropDownItems.Add(
                        title + " [" + noteID.ToString("D4") + "]",
                        null,
                        delegate
                        {
                            OpenNote(noteID);
                        });
                }
            };
        }

        private void IconForm_FormClosing(object sender, FormClosingEventArgs e)
        {
            NoteForm[] notes = openedNotes.ToArray();

            foreach (NoteForm note in notes)
            {
                if (!note.IsDisposed)
                {
                    note.CloseForApplicationExit();
                }
            }
        }

        private void Icon_MouseDown(object sender, MouseEventArgs e)
        {
            if (e.Button != MouseButtons.Left)
                return;

            dragging = true;
            moved = false;

            mouseStart = Cursor.Position;
            formStart = this.Location;
        }

        private void Icon_MouseMove(object sender, MouseEventArgs e)
        {
            if (!dragging)
                return;

            Point current = Cursor.Position;

            int dx = current.X - mouseStart.X;
            int dy = current.Y - mouseStart.Y;

            // 超過 4 像素才認定為拖曳
            if (Math.Abs(dx) > 4 || Math.Abs(dy) > 4)
            {
                moved = true;
            }

            if (moved)
            {
                this.Location = new Point(formStart.X + dx, formStart.Y + dy);
            }
        }

        private void Icon_MouseUp(object sender, MouseEventArgs e)
        {
            if (e.Button != MouseButtons.Left)
                return;

            dragging = false;

            // 沒有拖曳才建立便條紙
            if (!moved)
            {
                CreateNote();
            }
        }

        /* old
        private void CreateNote()
        {
            int id = GetNextNoteID();

            // 立即建立資料夾，保留這個編號
            string folder = Path.Combine(RootFolder, "Note" + id.ToString("D4"));

            Directory.CreateDirectory(folder);

            NoteForm note = new NoteForm(id);

            note.Text = "便條紙 " + id;

            // 每張便條紙稍微錯開
            note.StartPosition = FormStartPosition.Manual;

            int offset = (id % 5) * 25;

            note.Location = new Point(this.Right + 20 + offset, this.Top + offset);

            // 非模態顯示，可以同時開啟多張
            note.Show();

            Console.WriteLine(RootFolder);
        }
        */

        private void CreateNote()
        {
            int id = GetNextNoteID();

            string folder = Path.Combine(RootFolder, "Note" + id.ToString("D4"));

            Directory.CreateDirectory(folder);

            OpenNote(id);
        }

        private string RootFolder
        {
            get
            {
                //return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "StickyNote");
                return Path.Combine(Application.StartupPath, "StickyNote");
            }
        }

        private int GetNextNoteID()
        {
            Directory.CreateDirectory(RootFolder);

            int maxID = 0;

            string[] folders = Directory.GetDirectories(RootFolder, "Note*");

            foreach (string folder in folders)
            {
                string name = Path.GetFileName(folder);

                if (!name.StartsWith("Note"))
                    continue;

                int id;

                if (int.TryParse(name.Substring(4), out id))
                {
                    if (id > maxID)
                        maxID = id;
                }
            }

            return maxID + 1;
        }

        private void IconForm_Shown(object sender, EventArgs e)
        {
            LoadAllNotes();
        }

        /*
        private void LoadAllNotes()
        {
            if (!Directory.Exists(RootFolder))
                return;

            string[] folders = Directory.GetDirectories(RootFolder, "Note*");

            foreach (string folder in folders)
            {
                string name = Path.GetFileName(folder);

                if (!name.StartsWith("Note"))
                    continue;

                int id;

                if (!int.TryParse(name.Substring(4), out id))
                    continue;

                NoteForm note = new NoteForm(id);

                note.Text = "便條紙 " + id;

                note.StartPosition = FormStartPosition.Manual;

                int offset = (id % 5) * 25;

                note.Location = new Point(this.Right + 20 + offset, this.Top + offset);

                note.Show();
            }
        }
        */

        private void LoadAllNotes()
        {
            if (!Directory.Exists(RootFolder))
                return;

            string[] folders = Directory.GetDirectories(RootFolder, "Note*");

            foreach (string folder in folders)
            {
                string name = Path.GetFileName(folder);

                int id;

                if (!name.StartsWith("Note") || !int.TryParse(name.Substring(4), out id))
                    continue;

                if (GetSavedVisible(id))
                {
                    OpenNote(id);
                }
            }
        }

        private bool GetSavedVisible(int id)
        {
            string folder = Path.Combine(
                RootFolder,
                "Note" + id.ToString("D4"));

            string file = Path.Combine(folder, "window.ini");

            if (!File.Exists(file))
                return true;

            foreach (string line in File.ReadAllLines(file))
            {
                string[] parts = line.Split('=');

                if (parts.Length != 2)
                    continue;

                if (parts[0].Trim() == "Visible")
                {
                    bool visible;

                    if (bool.TryParse(
                        parts[1].Trim(),
                        out visible))
                    {
                        return visible;
                    }
                }
            }

            return true;
        }


        //這個方法專門負責開啟指定 ID 的便條紙。
        //這樣就不會因為使用者連續點擊同一個舊便條紙，而產生兩個相同 ID 的 Form。
        private void OpenNote(int id)
        {
            // 避免同一張便條紙重複開啟
            foreach (NoteForm existing in openedNotes)
            {
                if (!existing.IsDisposed && existing.NoteID == id)
                {
                    existing.Activate();
                    return;
                }
            }

            NoteForm note = new NoteForm(id);

            note.Text = "便條紙 " + id;

            note.StartPosition = FormStartPosition.Manual;

            int offset = (id % 5) * 25;

            note.Location = new Point(this.Right + 20 + offset, this.Top + offset);

            openedNotes.Add(note);

            note.FormClosed += delegate
            {
                openedNotes.Remove(note);
            };

            note.Show();
        }

        //這樣就能讀出 RTF 裡真正的第一行文字。
        private string GetNoteTitle(int id)
        {
            string folder = Path.Combine(
                RootFolder,
                "Note" + id.ToString("D4"));

            string file = Path.Combine(folder, "note.rtf");

            if (!File.Exists(file))
                return "便條紙 " + id;

            try
            {
                using (RichTextBox rtb = new RichTextBox())
                {
                    rtb.LoadFile(
                        file,
                        RichTextBoxStreamType.RichText);

                    if (rtb.Lines.Length > 0)
                    {
                        string title = rtb.Lines[0].Trim();

                        if (title.Length > 0)
                            return title;
                    }
                }
            }
            catch
            {
                // 檔案無法讀取時使用預設標題
            }

            return "便條紙 " + id;
        }

        private void OpenAllNotes()
        {
            if (!Directory.Exists(RootFolder))
                return;

            string[] folders = Directory.GetDirectories(RootFolder, "Note*");

            foreach (string folder in folders)
            {
                string name = Path.GetFileName(folder);

                if (!name.StartsWith("Note"))
                    continue;

                int id;

                if (!int.TryParse(name.Substring(4), out id))
                    continue;

                // 已開啟的便條紙，OpenNote() 會自動避免重複
                OpenNote(id);
            }
        }
    }
}
