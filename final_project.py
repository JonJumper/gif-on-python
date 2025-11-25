import imageio.v3 as iio 

filenames = ['mario1.png', 'mario2.png', 'mario3.png']

images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('mariowalking.gif', images, duration = 300, loop = 0)



