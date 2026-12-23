/*
  projects.js
  -----------
  The list of projects shown in the Projects section. To add, remove or
  reorder a project, edit this list only; main.js builds the cards from it.
  Wording follows the Projects section of the CV.

  Fields
    title       card title
    category    'software' | 'ml' | 'game'  (used by the filter buttons)
    image       thumbnail, 640x360 SVG in the same style as the others
    badge       optional label shown on the image (e.g. 'MSc project')
    summary     one or two sentences
    metrics     optional list of { value, label } shown as highlight numbers
    tech        list of technologies, shown as tags
    links       list of { type: 'case' | 'live' | 'code' | 'report', url, label? }
                'case' opens a case-study page on this site (same tab)
    featured    true = wider card, listed first
*/

const PROJECTS = [
  {
    title: 'Surgical instrument segmentation in laparoscopic video',
    category: 'ml',
    featured: true,
    badge: 'MSc project · KCL',
    // Original diagram: the dataset's surgical frames can't be published.
    image: 'images/laparoscopic-pipeline.svg',
    summary: 'A PyTorch U-Net that segments surgical instruments in laparoscopic video, including frames with no tool. I audited the dataset (44 mislabelled frames fixed), ran controlled resolution and augmentation experiments, and analysed failures by type, tool size and visual condition.',
    metrics: [
      { value: '0.6995', label: 'mean IoU on tool-present frames' },
      { value: '0.7010', label: '± 0.0026 across five folds' },
      { value: '12 → 3', label: 'missed tools vs baseline' }
    ],
    tech: ['Python', 'PyTorch', 'U-Net', 'CVAT', 'Google Colab'],
    links: [
      { type: 'case', url: 'laparoscopic.html' }
      // TODO: add the report and code links, e.g.
      // { type: 'report', url: 'https://...' },
      // { type: 'code', url: 'https://github.com/Renzo-Moises/...' }
    ]
  },
  {
    title: 'Electrical J',
    category: 'software',
    featured: true,
    image: 'images/electricalj.svg',
    summary: 'Prototype website for a London electrician and handyman business, with an instant quote calculator, an online booking calendar, a filterable gallery and a validated contact form, all in plain JavaScript.',
    tech: ['JavaScript', 'HTML', 'CSS'],
    links: [
      { type: 'live', url: 'https://renzo-moises.github.io/ElectricalJ/' },
      { type: 'code', url: 'https://github.com/Renzo-Moises/ElectricalJ' }
    ]
  },
  {
    title: 'Food calories tracker',
    category: 'software',
    image: 'images/food-app.svg',
    summary: 'Dynamic website for tracking the calories you eat. Users register, then add, update, delete and search their own food entries.',
    tech: ['Node.js', 'MongoDB', 'HTML'],
    links: [
      // Heroku's free tier closed in Nov 2022, so the old live link no longer works.
      // Redeploy (e.g. Render or Railway) and add { type: 'live', url: '...' }.
      { type: 'code', url: 'https://github.com/Renzo-Moises/food-app' }
    ]
  },
  {
    title: 'Tic Tac Toe (3x3 & 5x5)',
    category: 'game',
    image: 'images/tictactoe.svg',
    summary: 'Two-player browser game with a classic 3x3 mode and an uneven 5x5 variant where O moves twice per turn but needs 5 in a row.',
    tech: ['JavaScript', 'HTML', 'CSS'],
    links: [
      { type: 'live', url: 'https://renzo-moises.github.io/Tictactoe/' },
      { type: 'code', url: 'https://github.com/Renzo-Moises/Tictactoe' }
    ]
  },
  {
    title: 'Space Adventure',
    category: 'game',
    image: 'images/space-adventure.svg',
    summary: 'Platform game with multiple levels, each with its own assets and mechanics.',
    tech: ['C#', 'Unity'],
    links: [
      { type: 'live', url: 'https://play.unity.com/mg/other/my-new-microgame-7233' }
    ]
  },
  {
    title: 'Credit card default prediction',
    category: 'ml',
    image: 'images/credit-card.svg',
    summary: 'Predicting default for 30,000 credit-card clients with decision trees, random forests and k-NN. The best model reached 82% accuracy, against a 77.9% "always no default" baseline.',
    tech: ['Python', 'scikit-learn', 'pandas', 'Matplotlib'],
    links: [
      { type: 'report', url: 'reports/credit-card-default.pdf' }
    ]
  },
  {
    title: 'Deep learning classifiers',
    category: 'ml',
    image: 'images/deep-learning.svg',
    summary: 'Neural networks for two tasks: classifying IMDB movie reviews as positive or negative (89% validation accuracy) and recognising handwritten digits 0–9. Compared seven network designs and used dropout and L2 regularisation to control overfitting.',
    tech: ['Python', 'TensorFlow', 'Keras', 'Matplotlib'],
    links: [
      { type: 'report', label: 'Movie reviews', url: 'reports/movie-review-sentiment.pdf' },
      { type: 'report', label: 'Digits 0–9', url: 'https://drive.google.com/file/d/1X_ytMcEazEAC1PVEXHzg89057jTlG5j1/view?usp=sharing' }
    ]
  },
  {
    title: 'Violent crime in England and Wales, 2021',
    category: 'ml',
    image: 'images/uk-violence.svg',
    summary: 'Exploratory analysis of ONS data on who experiences violent crime, by age, sex, sexual orientation, disability and region, with a choropleth map of regional rates.',
    tech: ['Python', 'pandas', 'Matplotlib', 'GeoPandas'],
    links: [
      { type: 'report', url: 'reports/violence-england-wales-2021.pdf' }
    ]
  },
  {
    // Not on the CV. Kept for now; decide later whether to drop it.
    title: 'Metal or rock?',
    category: 'ml',
    image: 'images/metal-or-rock.svg',
    summary: 'A nearest-neighbour classifier written from scratch that tells metal from rock in sonar data, comparing Manhattan, Euclidean and Minkowski distance. 92.8% test accuracy.',
    tech: ['Python', 'NumPy', 'pandas', 'Jupyter'],
    links: [
      { type: 'report', url: 'reports/metal-or-rock-knn.pdf' }
    ]
  }
];

// Filter buttons, in display order. `id` matches project.category.
const CATEGORIES = [
  { id: 'all', label: 'All' },
  { id: 'ml', label: 'Machine learning & data' },
  { id: 'software', label: 'Software & web' },
  { id: 'game', label: 'Games' }
];
