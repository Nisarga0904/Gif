import imageio.v3 as iio
filenames = ['team-pic1.png', 'team-pic2.png']
images = [ ]
for filename in filenames:
  images.append(iio.imread(filename))
  iio.imwrite('team.gif', images, duration = 500, loop = 0)

#chicken gif
  import imageio.v3 as iio
filenames = ['chicklet1.png', 'chicklet2.png','chicklet3.png','chicklet4.png']
images = [ ]
for filename in filenames:
  images.append(iio.imread(filename))
  iio.imwrite('chicken.gif', images, duration = 500, loop = 0)
#hippocorn gif
  import imageio.v3 as iio
filenames = ['hippocorn1.png', 'hippocorn2.png','hippocorn3.png','hippocorn4.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))
  iio.imwrite('hippocorn.gif', images, duration = 500, loop = 0)
#nyan-cat gif
  import imageio.v3 as iio
filenames = ['nyan-cat1.png', 'nyan-cat2.png','nyan-cat3.png','nyan-cat4.png']
images = [ ]
for filename in filenames:
  images.append(iio.imread(filename))
  iio.imwrite('nyan-cat.gif', images, duration = 500, loop = 0)