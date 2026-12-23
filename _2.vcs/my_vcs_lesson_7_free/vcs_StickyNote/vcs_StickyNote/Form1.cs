using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Windows.Forms;

namespace vcs_StickyNote
{
    public partial class Form1 : Form
    {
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
            // Icon 視窗設定
            this.FormBorderStyle = FormBorderStyle.None;

            this.Size = new Size(80, 80);

            this.StartPosition = FormStartPosition.Manual;

            this.Location = new Point(100, 100);

            this.TopMost = true;

            this.ShowInTaskbar = false;

            this.BackColor = Color.Gold;

            // 顯示一個便利貼符號
            Label label = new Label();

            label.Text = "NOTE";

            label.Font = new Font("Arial", 12, FontStyle.Bold);

            label.TextAlign = ContentAlignment.MiddleCenter;

            label.Dock = DockStyle.Fill;

            label.BackColor = Color.Gold;

            this.Controls.Add(label);

            // Form 與 Label 都接收滑鼠事件
            this.MouseDown += Icon_MouseDown;
            this.MouseMove += Icon_MouseMove;
            this.MouseUp += Icon_MouseUp;

            label.MouseDown += Icon_MouseDown;
            label.MouseMove += Icon_MouseMove;
            label.MouseUp += Icon_MouseUp;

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
            label.ContextMenuStrip = menu;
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

        private void CreateNote()
        {
            noteCount++;
            /*
            NoteForm note = new NoteForm();

            note.Text = "便條紙 " + noteCount;

            // 每張便條紙稍微錯開
            note.StartPosition =
                FormStartPosition.Manual;

            note.Location = new Point(
                this.Right + 20 + (noteCount % 5) * 25,
                this.Top + (noteCount % 5) * 25);

            // 非模態顯示，可以同時開啟多張
            note.Show();
            */
        }

    }
}
