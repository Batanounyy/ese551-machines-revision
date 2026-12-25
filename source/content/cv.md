=== lec1 | lectures | Lecture 1 | What vision is and how a digital image is born | Lecture 1, 47 slides
## Three fields that look alike
| Field | Goes from | To | Example |
|---|---|---|---|
| Image processing | image | image | denoise, sharpen, enhance |
| Computer graphics | model | image | render a known 3D scene (the **forward** problem) |
| Computer vision | image | model or meaning | recover shape, objects, what happened (the **inverse** problem) |

Vision tries to undo image formation: it starts from 2D numbers and works back to the 3D causes.

::: rule Why vision is hard (exam favourite)
- **Ill-posed inverse problem**: many different 3D scenes give the same 2D image.
- **Loss of depth**: projection removes one full dimension.
- **Nuisance variation**: illumination, viewpoint, scale, occlusion, deformation, background clutter, motion, and different members of one class.
- **Semantic gap**: the pixels are numbers. "Cat" is a concept, and nothing in the array says cat.
:::

## The pinhole camera
!fig pinhole | Similar triangles on both sides of the pinhole give the projection equation.

::: rule Perspective projection
$$x=\frac{fX}{Z},\qquad y=\frac{fY}{Z}$$
$f$ is the focal length, $(X,Y,Z)$ the scene point, $Z$ the depth. You divide by depth, so far objects look small and **depth is lost**.
:::

::: ex Two objects, one image size {Practice Sheet 1, Q3}
A 1 m object stands at 10 m and a 2 m object stands at 20 m, in front of the same pinhole camera. What do their images show?
---
1. First object: $x_1=f\cdot\frac{1}{10}=0.1f$
2. Second object: $x_2=f\cdot\frac{2}{20}=0.1f$
3. Same image size. One picture cannot tell the two scenes apart, because depth is lost.
:::

::: ex Height on the sensor {Practice Sheet 1, Q22}
A person 1.8 m tall stands 12 m from a pinhole camera with $f=6$ mm. How tall is the image on the sensor?
---
1. $y=\dfrac{fY}{Z}=\dfrac{6\text{ mm}\times1.8}{12}$
2. $y=0.9$ mm. Doubling $Z$ halves the image.
:::

## From pinhole to lens
- **Aperture trade-off**: a small hole gives a sharp but dim image, a large hole gives a bright but blurred one.
- A lens collects a bundle of rays and focuses them. Thin-lens law: $\frac{1}{z_i}+\frac{1}{z_o}=\frac{1}{f}$
- Focal length sets magnification and **field of view**: $\text{FoV}=2\arctan\!\left(\frac{d}{2f}\right)$, where $d$ is the sensor size. Longer $f$ means narrower view.
- **Depth of field**: only a range of depths is sharp, and the aperture sets that range.
- Real lenses add **radial distortion** (straight lines bow outward: barrel). Calibration corrects it.

## Sampling and quantization
!fig formation | A real scene becomes a matrix in two steps.
- **Sampling** cuts space into a $W\times H$ grid of pixels. This is spatial resolution.
- **Quantization** rounds each intensity to one of $L$ levels. With 8 bits: 0 to 255 (0 black, 255 white).
- An image is a function $f(x,y)$ that gives intensity, stored as a matrix `I(row, col)` with the origin at the **top-left**.
- Grayscale is one matrix. Colour is three.

## Colour spaces
| Space | What it holds | Use it for |
|---|---|---|
| RGB | three sensor channels | display. Brightness and colour are mixed |
| Grayscale | $Y=0.299R+0.587G+0.114B$ | structure and edges. Green weighs most because the eye is most sensitive to it |
| HSV | hue = which colour, saturation = purity, value = brightness | finding things **by colour** under changing light |

::: tip Rule of thumb
Detect by colour: go to HSV. Measure structure or edges: go to grayscale.
:::

## Images in NumPy and OpenCV
```python
img = cv2.imread('trial.jpg')            # B, G, R order
print(img.shape)                         # (rows, cols, channels)
px   = img[100, 200]                     # row 100, column 200
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
crop = img[50:200, 100:300]              # slicing = cropping
img[0:50, :] = (0, 0, 255)               # paint a red band (BGR)
cv2.imwrite('out.png', img)
```
::: watch Four classic traps
- `shape` is **(height, width, channels)**, and you index `img[y, x]`: row first.
- `cv2.imread` returns **BGR**. Matplotlib expects RGB, so red and blue look swapped unless you convert.
- `uint8` arithmetic in NumPy wraps around: $250+10$ becomes $4$. Cast before you add.
- An 8-bit hue in OpenCV runs **0 to 179** (degrees divided by 2). Yellow is about 20 to 35.
:::

## Where vision is used
Recognition (face ID, OCR, biometrics), medical imaging, autonomous driving, photography (panorama, HDR, portrait mode), industry (inspection, robotics, AR), remote sensing.

## Lab 1 in one line each
Load, show and save an image and print shape, dtype, min and max. Split B, G, R. Convert to gray and HSV and threshold by hue. Crop by slicing and paint a rectangle. Challenge: negative image ($255-I$) and brightness $+50$ without overflow.

::: mcq
Q: What makes computer vision an inverse problem?
- It applies filters to make pictures look better
* It infers unknown scene properties from measurements that can have several explanations
- It draws images from a fully known scene
- It turns sensor signals into pixels
> Graphics goes forward from scene to image. Vision goes back, and several scenes can explain one image.
Q: An array has shape (480, 640, 3). Which description is right?
- 480 px wide, 640 px tall
- 640 px wide, 480 px tall, origin at the bottom-left
* 640 px wide, 480 px tall, origin at the top-left
- three unrelated grayscale pictures
> Shape is (rows, cols, channels), so height comes first, and y grows downward from the top-left.
Q: `roi = img[200:300, 100:400]` on that array. What is the shape of `roi`?
- (300, 100, 3)
- (100, 300)
* (100, 300, 3)
- (200, 400, 3)
> Rows 200 to 299 are 100 rows, columns 100 to 399 are 300 columns, and the colour axis stays.
Q: Why does hue thresholding find a yellow line better than BGR thresholding, day and night?
- V carries the colour
- HSV removes noise
- Hue runs 0 to 255 so yellow is near 65
* Hue separates colour from brightness, so one hue range still works when the light changes
> Light mostly changes V. Remember that OpenCV stores 8-bit hue as 0 to 179.
:::

=== lec2 | lectures | Lecture 2 | Image filtering: convolution, Gaussian, sharpening, median | Lecture 2, 47 slides
## Two families of operations
| Point operation | Neighbourhood operation |
|---|---|
| output pixel depends only on the **same** input pixel | output pixel depends on a **window** around it |
| brightness, contrast, negative, threshold, gamma | blur, sharpen, denoise, edge detection |

::: rule Point operations
$$g=a\,f+b$$
$a$ is contrast (gain), $b$ is brightness (bias). Negative: $g=255-f$. Threshold: $g=255$ if $f>T$, else $0$.
:::

- The **histogram** $h(k)$ counts how many pixels have intensity $k$.
- Low contrast means a narrow histogram. **Equalization** stretches it over the full range using the cumulative distribution (CDF).
- OpenCV: `cv2.convertScaleAbs(img, alpha=a, beta=b)` and `cv2.equalizeHist(gray)`.

::: rule Histogram equalization, step by step
1. Count each level.
2. Build the CDF: running total divided by the number of pixels.
3. Map each level: $s=\text{round}\big((L-1)\cdot\text{CDF}\big)$
4. Replace every pixel by its new level.
:::
::: watch Equalization is risky on noisy images
On a night photo that is nearly all black, the CDF rises steeply over the dark levels, so dark sensor noise is stretched into visible gray grain. Equalization only remaps levels. It never creates information.
:::

## Linear filtering
Each new pixel is a weighted sum of its neighbours. The weights are the **kernel** (mask, filter).

!fig conv | Slide the kernel, multiply, add, write one number.

::: rule Correlation and convolution
$$\text{correlation: } G[i,j]=\sum_{u}\sum_{v}H[u,v]\,F[i+u,\,j+v]$$
$$\text{convolution: } G[i,j]=\sum_{u}\sum_{v}H[u,v]\,F[i-u,\,j-v]$$
Convolution **flips the kernel** both ways first. For symmetric kernels the two are the same. `cv2.filter2D` computes **correlation**.
:::

::: ex One pixel by hand {Lecture 2}
Local patch $\begin{bmatrix}10&5&3\\4&6&1\\1&1&8\end{bmatrix}$, kernel $\begin{bmatrix}0&0&0\\0&0.5&0\\0&1&0.5\end{bmatrix}$. Find the new centre pixel.
---
1. Multiply matching positions: $6(0.5)+1(1)+8(0.5)$
2. $=3+1+4=8$
:::

### Which kernel does what
| Kernel | Effect |
|---|---|
| 1 in the centre, 0 elsewhere | no change |
| 1 at the left (convolution), or at the right with `filter2D` | content shifts **left** by 1 pixel |
| all $1/9$ | box (mean) blur |
| $\frac1{16}\begin{bmatrix}1&2&1\\2&4&2\\1&2&1\end{bmatrix}$ | Gaussian blur |
| $\begin{bmatrix}0&-1&0\\-1&5&-1\\0&-1&0\end{bmatrix}$ | sharpen |
| $[-1\;0\;1]$ | horizontal change, so vertical edges |

### At the border
| Zero padding | Replicate | Reflect | Wrap |
|---|---|---|---|
| fills with 0, **darkens the border** | repeats the edge pixel | mirrors the image (OpenCV default) | treats the image as periodic, as the FFT does |

"Same" output keeps the size with padding. "Valid" output shrinks by kernel size minus 1.

::: ex Dark frame from zero padding {Practice Sheet 1, Q28}
Every pixel is 200. A $3\times3$ box filter uses zero padding. What happens at a corner and at an edge?
---
1. A corner window has only 4 real pixels: $200\cdot\frac49\approx89$
2. An edge window has 6 real pixels: $200\cdot\frac69\approx133$
3. The border goes dark. Reflect or replicate padding avoids it.
:::

## Gaussian smoothing
::: rule Gaussian kernel
$$G_\sigma(x,y)=\frac{1}{2\pi\sigma^2}\,e^{-\frac{x^2+y^2}{2\sigma^2}}$$
- Bigger $\sigma$: more blur, less noise, less detail.
- Kernel size $\approx 6\sigma+1$ (odd). For $\sigma=2$ use $13\times13$, for $\sigma=3$ use $19\times19$.
- Blur with $\sigma_1$ then $\sigma_2$ equals one blur with $\sigma=\sqrt{\sigma_1^2+\sigma_2^2}$.
:::
It is a **low-pass filter**. Frequency means how fast intensity changes across space, not how bright it is. `[50 51 50 52 51]` is low frequency, `[0 255 0 255 0]` is high.

| Box filter | Gaussian filter |
|---|---|
| all weights equal | near pixels weigh more |
| fast, but leaves square artefacts and leaks across edges | smooth, the same in all directions, separable: the standard choice |

Both reduce sensor noise, and both also blur real edges.

## Why convolution is so useful
- **Linear**: $(\alpha f_1+\beta f_2)*h=\alpha(f_1*h)+\beta(f_2*h)$
- **Shift-invariant**: the filter behaves the same everywhere.
- **Commutative and associative**: combine kernels first, filter once.
- **Separable** kernels: a 2D filter becomes a row pass and a column pass.

::: rule Cost per pixel
2D kernel: $K^2$ multiplications. Separable: $2K$. For $K=31$: $961\to62$, about 15 times fewer.
:::

$$\frac13\begin{bmatrix}1\\1\\1\end{bmatrix}\cdot\frac13\begin{bmatrix}1&1&1\end{bmatrix}=\frac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}$$

## Sharpening by unsharp masking
1. Blur the image: $f*G$
2. Take the detail: $d=f-f*G$
3. Add it back: $f_{sharp}=f+\alpha\,(f-f*G)$, with $\alpha$ about 0.5 to 1.5

::: ex Sharpen one pixel {Lecture 2 and Lecture 3 activity}
Patch $\begin{bmatrix}20&20&20\\20&100&20\\20&20&20\end{bmatrix}$. (a) Sharpen the centre with $\begin{bmatrix}0&-1&0\\-1&5&-1\\0&-1&0\end{bmatrix}$. (b) Box filter ($1/9$) with zero padding at the top-left pixel.
---
1. (a) $5(100)-(20+20+20+20)=500-80=420$. Stored as `uint8` it saturates at 255.
2. (b) Only four real pixels are inside the window: $\frac{20+20+20+100}{9}=\frac{160}{9}\approx17.8$
:::
::: watch Noise is detail too
Sharpening amplifies noise. Clean first, then sharpen.
:::

## The median filter
Sort the window and take the middle value. It is **nonlinear**, so no convolution kernel can do it.

::: ex Median against an outlier {Lecture 2}
Window: 50, 52, 51, 49, 255, 52, 51, 48, 50. Find the median.
---
1. Sort: 48, 49, 50, 50, **51**, 51, 52, 52, 255
2. The 5th of 9 values is $51$. The spike 255 has no influence.
:::

::: rule Match the filter to the noise
Gaussian (sensor) noise: Gaussian blur. Salt-and-pepper noise: median filter. The median also keeps edges sharper than averaging.
:::

## Lab 2 in one line each
Write 2D convolution with nested loops and compare with `cv2.filter2D`. Compare box and Gaussian for $\sigma=1,3,7$. Sharpen with $\alpha=0.5,1,2$. Denoise Gaussian and salt-and-pepper noise with blur and median. Show separability.

::: mcq
Q: What separates convolution from correlation?
- Correlation flips the kernel
* Convolution flips the kernel before sliding it
- Convolution is nonlinear
- Correlation needs the Fourier domain
> For symmetric kernels the result is the same. `filter2D` is correlation.
Q: A $15\times15$ Gaussian. Multiplications per pixel, direct and separable?
- 225 and 225
- 30 and 225
* 225 and 30
- 15 and 15
> $K^2=225$ and $2K=30$.
Q: Window 12, 15, 14, 255, 13, 16, 0, 15, 14. Median and mean?
- 15 and 39.3
* 14 and 39.3
- 39.3 and 14
- 14 and 14
> Sorted: 0, 12, 13, 14, 14, 15, 15, 16, 255. Sum 354, divided by 9 is 39.3.
Q: `cv2.convertScaleAbs(img, alpha=1.5, beta=20)` on pixels 100 and 200 gives?
- 170 and 320
- 170 and 64
* 170 and 255
- 150 and 255
> $1.5(100)+20=170$. $1.5(200)+20=320$, which saturates at 255 (no wrap-around here).
Q: Why is the median good against salt-and-pepper noise?
- It averages all neighbours equally
* An extreme value cannot move a rank statistic much
- It assumes the noise is Gaussian
- It amplifies isolated peaks
> The outlier goes to the end of the sorted list.
:::

=== lec3 | lectures | Lecture 3 | Image pyramids and the Fourier transform | Lecture 3, 32 slides
## Why several scales
Objects appear at unknown sizes, and a fixed-size filter sees only one scale. A **pyramid** stacks copies of the image at lower and lower resolution. Work **coarse to fine**: find roughly at low resolution (cheap), refine at high resolution. Used in detection, blending, compression, optical flow, SIFT and CNN layers.

## Subsampling and aliasing
Throw away every second row and column: $\frac W2\cdot\frac H2=\frac{WH}4$. A $6\times6$ image keeps 9 pixels.

!fig aliasing | Sampling too slowly turns a fast wave into a fake slow one.

::: rule Nyquist
You need **at least 2 samples per cycle** of the finest pattern:
$$f_s\ge 2f_{max}$$
Below that, high frequencies disguise themselves as low ones. This is **aliasing**: moiré on striped shirts, the wagon-wheel effect, helicopter blades that look still.
:::
::: rule The fix
**Gaussian blur first, then subsample.** Never drop pixels from the raw image. A checkerboard shrunk correctly turns gray, because each pixel then covers black and white.
:::

::: ex Aliasing check {Lecture 3, example 1}
A line-scan sensor images a print whose finest detail is 30 cycles/mm. (a) Minimum sampling rate? (b) It samples at 45 samples/mm. Does it alias? (c) A 1200-pixel-wide image must become 300 pixels. How?
---
1. (a) $f_s\ge2f_{max}=2(30)=60$ samples/mm
2. (b) $45/30=1.5$ samples per cycle, less than 2, so **it aliases**: fine detail shows as a false coarse pattern.
3. (c) Blur then subsample. A factor of 4 is **two** `pyrDown` steps: $1200\to600\to300$.
:::
::: ex Largest pixel spacing {Practice Sheet 1, Q11}
A pattern reaches 25 cycles/cm. What is the largest pixel spacing without aliasing?
---
1. $f_s\ge 2(25)=50$ samples/cm
2. Spacing $\le \frac1{50}=0.02$ cm
:::
::: ex Stripes after decimation {Quiz 1 and its compensation quiz}
(a) Stripes repeat every 6 px and you keep every 4th pixel without blur. Aliasing? (b) Stripes repeat every 5 px. What is the largest whole-number factor that is still safe?
---
1. (a) Samples per period $=6/4=1.5<2$, so **yes, it aliases**.
2. (b) Need $5/k\ge2$, so $k\le2.5$. Largest integer: $k=2$ (2.5 samples per period).
:::

## Gaussian pyramid
!fig pyramid | Each level: blur, then keep every second pixel.
$$G_{i+1}=\text{down}_2\big(\text{blur}(G_i)\big)$$
- Each level has half the width and half the height, so a quarter of the pixels.
- Total storage: $1+\frac14+\frac1{16}+\dots=\frac43$ of the original, only 33% extra.
- `cv2.pyrDown(img)` shrinks, `cv2.pyrUp(small)` grows.
- `pyrUp` does **not** undo `pyrDown`. The blur destroyed detail.

## Making an image bigger
| Method | Uses | Look |
|---|---|---|
| Nearest neighbour | 1 pixel | fast, blocky |
| Bilinear | weighted average of 4 | smoother |
| Bicubic | weighted average of 16 | smoother with more detail |

Interpolation is also used for rotation and warping.

## Laplacian pyramid
$$L_i=G_i-\text{pyrUp}(G_{i+1})\qquad G_i=L_i+\text{pyrUp}(G_{i+1})$$
Each level stores the **detail lost** between two Gaussian levels (a band-pass image). Keep **all** Laplacian levels **and** the coarsest Gaussian level, and reconstruction is exact.

Why store detail? Compression (mostly near zero, cheap to code), seamless blending, and editing one scale only.

::: ex Pyramid sizes {Lecture 3, example 2}
A $512\times512$ image has a 5-level Gaussian pyramid. (a) Sizes. (b) Total pixels, compared with the 4/3 rule. (c) At one pixel $G_0=90$ and $\text{pyrUp}(G_1)=78$. Find $L_0$ and rebuild $G_0$.
---
1. (a) $512^2,256^2,128^2,64^2,32^2$ = 262,144, 65,536, 16,384, 4,096, 1,024
2. (b) Sum $=349{,}184=1.332\times262{,}144$. The limit is $4/3=1.3333$.
3. (c) $L_0=90-78=12$. Rebuild: $12+78=90$.
:::

## Multi-scale blending
Cut and paste leaves a visible seam. A simple fade leaves a ghost band. Pyramid blending:
1. Build Laplacian pyramids of both photos.
2. Blend each level with a mask blurred to that level's scale.
3. Collapse the blended pyramid. The seam disappears.

## The Fourier view
Every image is a weighted sum of 2D sinusoids. Each has a **frequency, orientation, amplitude and phase**.
- Low frequencies: smooth shading, global shape. High frequencies: edges, texture, noise.
- Nothing is lost. The same information is reorganised.
```python
F   = np.fft.fft2(gray)
Fs  = np.fft.fftshift(F)               # move DC to the centre
mag = 20*np.log(np.abs(Fs) + 1)        # log magnitude to see it
```
- After the shift, the **centre is low frequency** and the edges are high.
- Natural images put most energy at the centre. Amplitude says *which* frequencies, **phase says where** the structures sit (phase matters most).

::: rule Convolution theorem
$$f*h\;\Longleftrightarrow\;F\cdot H$$
Convolution in space is multiplication in frequency. For big kernels: FFT, multiply, inverse FFT is faster.
:::
| Filter | In the spectrum |
|---|---|
| Gaussian blur (low-pass) | keep the centre, remove the rim |
| Sharpening, edges (high-pass) | remove the centre, keep the rim |

A hard-edged disc mask causes **ringing** near strong edges. A Gaussian mask avoids it.

## Hybrid images
$$\text{hybrid}=\text{lowpass}(A)+\text{highpass}(B)$$
Far away the eye keeps only low frequencies, so you see A. Close up the high frequencies win, so you see B. Each image has its own cutoff $\sigma$.

::: ex 1D derivative filter {Lecture 3 activity}
Filter the row $[20,20,60,60,60,30,30]$ with $h=[-1,0,1]$, correlation, valid positions only. What does the result locate?
---
1. Each output is right neighbour minus left neighbour.
2. $60-20=40,\;60-20=40,\;60-60=0,\;30-60=-30,\;30-60=-30$
3. Output $[40,40,0,-30,-30]$. Large values mark the **edges**: positive where it gets brighter, negative where it gets darker.
:::

## Lab 3 in one line each
Build a 5-level pyramid. Rebuild the image exactly from its Laplacian pyramid. Show log spectra. Filter with circular masks. Make a hybrid image. Challenge: blend two photos.

::: mcq
Q: What is wrong with `level1 = img[::2, ::2]` as a pyramid step?
- Nothing, `pyrDown` does exactly this
- The slicing is invalid
* There is no blur first, so it can alias
- The image must be float
> `cv2.pyrDown` blurs, then drops pixels.
Q: A 640×480 image goes through three `pyrDown` calls. Size?
- 320×240
- 160×120
* 80×60
- 40×30
> Halve three times. As a NumPy shape: (60, 80).
Q: What does a Laplacian level store?
- A binary mask
- A histogram
* A Gaussian level minus the upsampled next level
- The camera pose
> The detail lost between two scales.
Q: You keep only a small disc at the centre of the shifted spectrum. The inverse FFT looks...
* blurred, maybe with ringing near strong edges
- sharper
- like an edge map
- the same but darker
> The centre holds low frequencies, so this is a low-pass filter.
Q: What must you keep to rebuild an image exactly from a Laplacian pyramid?
- only the finest Laplacian level
- only the Gaussian levels
- only the coarsest Gaussian level
* all Laplacian levels and the coarsest Gaussian level
> Start from the coarsest level and add back each detail band.
:::

=== lec4 | lectures | Lecture 4 | Edges, Canny, Hough and Harris corners | Lecture 4, 43 slides
## What an edge is
An **edge** is a place where intensity changes quickly. Causes: change of surface direction, change of depth, change of surface colour, change of illumination (shadow). A shadow edge is a real edge but not an object boundary.

!fig edge1d | A step in intensity gives a spike in the derivative.

::: rule Image gradient
$$\nabla f=\left[\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right]\qquad \|\nabla f\|=\sqrt{G_x^2+G_y^2}\qquad \theta=\text{atan2}(G_y,G_x)$$
The gradient points toward the **brighter** side. The edge runs **perpendicular** to it.
:::
::: rule Sobel kernels
$$S_x=\begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix}\qquad S_y=\begin{bmatrix}-1&-2&-1\\0&0&0\\1&2&1\end{bmatrix}$$
A derivative with a little smoothing built in. In the image, $y$ grows **downward**.
:::

::: ex Sobel at one pixel {Lecture 4, example 1}
Patch $\begin{bmatrix}10&10&10\\10&10&50\\10&50&90\end{bmatrix}$. Find $G_x$, $G_y$, magnitude and orientation at the centre.
---
1. $G_x=(10+2\cdot50+90)-(10+2\cdot10+10)=200-40=160$
2. $G_y=(10+2\cdot50+90)-(10+2\cdot10+10)=200-40=160$
3. $\|\nabla f\|=\sqrt{160^2+160^2}=226.3$
4. $\theta=\text{atan2}(160,160)=45^\circ$: the gradient points **down-right**, toward the bright corner. The edge is perpendicular to it, along the "/" diagonal.
:::
::: tip Fast way
$G_x$ = right column minus left column, $G_y$ = bottom row minus top row, both with weights 1, 2, 1.
:::

## Derivatives hate noise
Differentiating a noisy signal gives a mess. **Smooth first**. Because convolution is associative, $\frac{d}{dx}(f*G)=f*\frac{dG}{dx}$: one filter, the **derivative of Gaussian**, does both. Small $\sigma$ finds fine detail, large $\sigma$ finds major boundaries.

## Canny edge detector
!fig canny | Four steps from pixels to clean edges.
1. **Smooth and differentiate**: Gaussian blur, then Sobel. Gives thick ridges.
2. **Non-maximum suppression (NMS)**: keep a pixel only if it is the largest along the gradient direction. Edges become 1 pixel thin.
3. **Double threshold**: at least $T_{high}$ is strong, between the two is weak, below $T_{low}$ is thrown away.
4. **Hysteresis**: keep a weak pixel only if it connects to a strong one, directly or through other kept pixels.

It was designed for good detection, good localisation and a single response per edge.

::: ex Hysteresis on a grid {Lecture 4, example 2}
After NMS these magnitudes survive, with $T_{low}=25$, $T_{high}=60$ and 8-connectivity. Row 1: 72 in column 2. Row 2: 41 in column 3. Row 3: 35 in column 4. Row 4: 38 in column 1 and 18 in column 5. Classify them and give the final edge.
---
1. $72\ge60$: **strong**. 41, 35 and 38 are in $[25,60)$: **weak**. $18<25$: **discarded**.
2. 41 touches 72 diagonally: kept. 35 touches the kept 41: kept (the edge **chains**).
3. 38 touches no strong or kept pixel: dropped.
4. Final edge: **72, 41, 35**.
5. Why not one threshold? A high one loses 41 and 35. A low one keeps the isolated 38 as noise.
:::

```python
gray  = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur  = cv2.GaussianBlur(gray, (5,5), 1.4)
edges = cv2.Canny(blur, 50, 150)      # T_high = 2 to 3 x T_low
```
| Symptom | Fix |
|---|---|
| too many edges | raise the thresholds, or blur more |
| broken contours | lower $T_{low}$ |
| missing faint edges | lower $T_{high}$ |

## Hough transform: voting for lines
Least squares fails with several lines, outliers and gaps. In Hough, **every edge pixel votes** for every line it could lie on.

!fig hough | A line is one point in (ρ, θ) space. A pixel is one sinusoid.

::: rule Line in normal form
$$\rho=x\cos\theta+y\sin\theta$$
$\rho$ is the distance from the origin to the line, $\theta$ the angle of its normal. It stays finite for vertical lines, where $y=mx+b$ needs $m=\infty$.
:::
- One pixel gives one **sinusoid** of votes.
- Collinear pixels give sinusoids that cross in one cell: a **peak**.
- Cost: number of edge pixels times number of $\theta$ bins. A finer grid is more precise but needs more memory and time.
- Hidden or broken lines still win, just with fewer votes.

::: ex Voting by hand {Lecture 4, example 3}
Edge pixels $(1,5),(3,3),(5,1),(4,4)$. (a) $\rho$ at $\theta=0^\circ$. (b) $\rho$ at $\theta=45^\circ$. (c) Where is the peak and which line is it? (d) $(\rho,\theta)$ of the vertical line $x=3$.
---
1. (a) $\rho=x$: 1, 3, 5, 4. Four different cells, no peak.
2. (b) $\rho=0.707(x+y)$: 4.24, 4.24, 4.24 and $0.707(8)=5.66$
3. (c) Peak at $(\theta=45^\circ,\rho=4.24)$ with **3 votes**: the line $x+y=6$. The point $(4,4)$ votes elsewhere and harms nothing.
4. (d) $\theta=0^\circ,\ \rho=3$
:::

**Circles**: $(x-a)^2+(y-b)^2=r^2$ has three unknowns, so the accumulator is 3D and expensive. OpenCV votes only along the gradient direction (`HOUGH_GRADIENT`).

`cv2.HoughLinesP` returns segments with end points. Knobs: vote threshold, `minLineLength`, `maxLineGap`. For circles: `minDist`, `minRadius`, `maxRadius`. A clean Canny map is most of the success.

::: rule Lane detector pipeline
Gray + blur → Canny → **ROI mask** (trapezoid) → HoughLinesP → slope filter + average → overlay.
Left lane has negative slope, right lane positive (because $y$ points down). The ROI mask is cheap domain knowledge and gives the biggest gain.
:::

## Corners: the window test
!fig window | Slide a small window and watch what changes.
| Region | When you slide the window | Good for tracking? |
|---|---|---|
| Flat | no change anywhere | no |
| Edge | no change **along** the edge (the **aperture problem**) | no |
| Corner | change in every direction | yes |

::: rule Structure matrix and Harris response
$$E(u,v)\approx[u\;v]\,M\begin{bmatrix}u\\v\end{bmatrix}\qquad M=\sum_{x,y}w(x,y)\begin{bmatrix}I_x^2&I_xI_y\\I_xI_y&I_y^2\end{bmatrix}$$
$$R=\det M-k\,(\text{trace}\,M)^2=\lambda_1\lambda_2-k(\lambda_1+\lambda_2)^2,\qquad k\approx0.04\text{ to }0.06$$
:::
!fig harris | Read the two eigenvalues, or just the sign of R.
| Eigenvalues | $R$ | Label |
|---|---|---|
| both small | near 0 | **flat** |
| one large, one small | negative | **edge** |
| both large | large positive | **corner** |

**Steps**: gradients $I_x,I_y$ → products $I_x^2,I_y^2,I_xI_y$ → Gaussian window sum → $R$ at every pixel → threshold and NMS.

::: ex Classify and score {Lecture 4, example 4}
(a) Classify: (720, 690), (2, 5), (980, 15), (330, 310). (b) With $k=0.05$ find $R$ for (120, 90) and (500, 10).
---
1. (a) corner, flat, edge, corner
2. (b) First: $\det=10{,}800$, trace $=210$, $R=10{,}800-0.05(44{,}100)=+8{,}595$: **corner**
3. Second: $\det=5{,}000$, trace $=510$, $R=5{,}000-0.05(260{,}100)=-8{,}005$: **edge**
:::
::: ex From gradients to M {Lecture 4, example 5}
Gradient pairs $(I_x,I_y)$ in two $2\times2$ windows. A: $(10,0),(-10,0),(0,2),(0,-2)$. B: $(8,6),(-8,6),(8,-6),(-8,-6)$. Build $M$, classify, confirm with $k=0.04$.
---
1. A: $\sum I_x^2=200,\ \sum I_y^2=8,\ \sum I_xI_y=0$, so $\lambda=200,8$: **edge**
2. $R=1600-0.04(208)^2=1600-1730.6=-130.6<0$ ✓
3. B: $\sum I_x^2=256,\ \sum I_y^2=144,\ \sum I_xI_y=48-48-48+48=0$, so $\lambda=256,144$: **corner**
4. $R=36{,}864-0.04(400)^2=36{,}864-6{,}400=+30{,}464>0$ ✓
:::

::: rule What Harris survives
Rotation: yes. Brightness shift $I+b$: yes (derivatives remove it). Contrast $a\cdot I$: only partly, $R$ rescales so a fixed threshold drifts. **Scale: no.** A corner at one scale can look like an edge at another. SIFT fixes this.
:::
```python
R   = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)
pts = cv2.goodFeaturesToTrack(gray, 200, 0.01, 10)   # Shi-Tomasi: min(l1, l2)
```
::: watch The slides and the sheet disagree
Lecture 4 says `cornerHarris` needs `float32` input. Practice Sheet 1 (Q21) says 8-bit also works. The sheet is right: OpenCV accepts 8-bit or float single-channel images. You still threshold $R$ and apply NMS yourself.
:::

## Labs 4 and 5 in one line each
Lab 4: Canny with 3 threshold pairs, Hough on drawn shapes, coin counter, lane detector. Lab 5: build Harris from scratch (Sobel, products, Gaussian sum, $R$, threshold $0.01R_{max}$, NMS) and compare with OpenCV.

::: mcq
Q: What is non-maximum suppression for?
- Removing pixels below the low threshold
* Thinning thick gradient ridges to one-pixel edges
- Joining weak pixels to strong ones
- Blurring before the gradient
> It keeps only local maxima along the gradient direction.
Q: In (θ, ρ) space, one edge pixel becomes...
- a single cell
* a sinusoid with one vote in each θ column
- a straight line
- a circle
> Every line through the pixel is one (θ, ρ) pair.
Q: `cv2.Canny(img, 100, 105)` will most likely give...
- very thick edges
* broken edges, because the weak band is too narrow for hysteresis
- an error
- every edge in the image
> Use a ratio of about 2:1 to 3:1.
Q: Sobel gives $G_x=30$, $G_y=40$. Magnitude and angle?
- 70 and 36.9°
- 50 and 36.9°
- 70 and 53.1°
* 50 and 53.1°
> A 3-4-5 triangle, and atan2(40, 30) = 53.1°. Never add magnitudes.
Q: Shi-Tomasi keeps windows with $\min(\lambda_1,\lambda_2)>100$. A (400, 150), B (900, 4), C (90, 85). Which pass?
* only A
- A and B
- A and C
- all three
> The minimum values are 150, 4 and 85.
Q: Which change will most likely lose Harris corners?
- rotate by 30°
- add 20 to every pixel
- mirror the image
* enlarge the image 3 times
> Harris is not scale-invariant.
:::

=== lec5 | lectures | Lecture 5 | Feature descriptors and matching: SIFT and ORB | Lecture 5, 31 slides
## Detect, describe, match
1. **Detect** repeatable keypoints (Harris corners, scale-space extrema): $(x,y,\text{scale},\text{orientation})$.
2. **Describe** the neighbourhood as a vector: a fingerprint.
3. **Match** by descriptor distance and reject ambiguous pairs. The result is a list of point pairs that geometry can use.

A keypoint without a descriptor is anonymous. A descriptor without a good keypoint is useless.

### What makes a good fingerprint
- **Invariance**: the same point gives the same descriptor after rotation, scale, brightness and small viewpoint change.
- **Distinctiveness**: different points give different descriptors.
- Raw pixel patches fail both: rotation scrambles them and lighting shifts every value.

## SIFT, step 1: keypoints with their own scale
- **Scale space**: blur the image with larger and larger $\sigma$. A big blob shows up only at a big $\sigma$.
- **Difference of Gaussians**: $\text{DoG}(\sigma)=\text{blur}(k\sigma)-\text{blur}(\sigma)$. It keeps structure of one size.
- A keypoint must beat all **26 neighbours** in $(x,y,\sigma)$: 8 around it, 9 above, 9 below. So it has a position **and** a size.
- Low-contrast and edge-like responses are thrown away.
- Why it works: zoom the photo and the same point fires at a proportionally different $\sigma$.

## SIFT, step 2: the 128-number fingerprint
!fig sift | 4 × 4 cells, 8 direction bins each.
1. Find the dominant gradient direction and **rotate** the patch to it.
2. Take a $16\times16$ window at the keypoint's scale. A Gaussian weight makes the centre count most.
3. Split it into a $4\times4$ grid of cells.
4. In each cell build an **8-bin histogram** of gradient directions, weighted by magnitude.
5. $4\times4\times8=128$ numbers. Normalise to unit length, clamp values at 0.2, normalise again.

Directions ignore brightness offsets, histograms forgive small shifts, the grid remembers what is where.

SIFT survives viewpoint change (out-of-plane rotation) up to about 60°, big lighting changes, any in-plane rotation and scale. It is not truly real-time.

## ORB: fast enough for a phone
**BRIEF** compares pairs of pixels in a smoothed patch: "is A brighter than B?" gives one bit. **ORB** = oriented **FAST** corners + **rotated BRIEF**, 256 bits.

| | SIFT | ORB |
|---|---|---|
| Descriptor | 128 floats = 512 bytes | 256 bits = 32 bytes |
| Distance | Euclidean (L2) | **Hamming** (XOR, count the ones), about 100 times faster |
| Rotation, scale | built in | rotation yes, scale through an image pyramid |
| Best for | accuracy, wide viewpoint change, stitching | real-time, mobile, SLAM |

**SLAM** (simultaneous localization and mapping): a device builds a map of an unknown place while finding its own position in it.

## Matching and Lowe's ratio test
Every query always has a nearest neighbour, even if the true point is hidden. On a fence, all pickets look alike, so a small distance proves nothing. Compare with the **runner-up**:

::: rule Lowe's ratio test
$$\frac{d_1}{d_2}<0.75\;\Rightarrow\;\text{accept}$$
$d_1$ is the best distance, $d_2$ the second best. A true match is a lonely winner. A ratio near 1 means ambiguous. At 0.8 it removes about 90% of false matches and loses under 5% of true ones.
:::
!fig ratio | Two queries, two decisions.

::: ex Ratio test and Hamming distance {Lecture 5, example 1}
(a) Distances (nearest, second): A (0.15, 0.60), B (0.33, 0.40). Accept or reject at 0.75? (b) ORB pieces $A=10110010$, $B=10010111$. Hamming distance, and which norm for the matcher?
---
1. A: $0.15/0.60=0.25<0.75$: **accept**
2. B: $0.33/0.40=0.825>0.75$: **reject**, ambiguous
3. $A\oplus B=00100101$, three ones, so the distance is **3**. Use `cv2.NORM_HAMMING`.
:::

```python
sift   = cv2.SIFT_create()
k1, d1 = sift.detectAndCompute(imgA, None)
k2, d2 = sift.detectAndCompute(imgB, None)
bf     = cv2.BFMatcher(cv2.NORM_L2)              # ORB: cv2.NORM_HAMMING
pairs  = bf.knnMatch(d1, d2, k=2)                # best and second best
good   = [m for m, n in pairs if m.distance < 0.75*n.distance]
```
::: watch The silent bug
ORB with `NORM_L2` runs without an error, but the matches look random. Binary descriptors need Hamming.
:::

## How good is a matcher?
::: rule True and false positive rate
$$\text{TPR}=\frac{TP}{\text{all correct matches}}\qquad\text{FPR}=\frac{FP}{\text{all incorrect matches}}$$
Loosen the threshold: both rise. Sweep it and plot TPR against FPR: the **ROC curve**. The area under it (**AUC**) is 1 for perfect, 0.5 for guessing.
:::
::: ex TPR and FPR {Lecture 5}
1000 candidate matches: 800 correct, 200 wrong. At ratio 0.6, 600 correct and 100 wrong survive.
---
1. $\text{TPR}=600/800=\frac34$
2. $\text{FPR}=100/200=\frac12$
:::

## RANSAC, first look
Even after the ratio test some matches are wrong, and one bad point ruins least squares. Sample a tiny set, fit, count the matches that agree (**inliers**), repeat, keep the best. Full treatment in Lecture 6.

::: ex Design answer: poster recogniser {Lecture 5, example 2}
A museum app must decide from live phone video whether a known poster is in view, at any rotation and moderate distance. Classical tools only. Give stages, reasons, one failure and its fix.
---
1. Gray + light Gaussian blur: cuts sensor noise before gradients.
2. ORB keypoints and descriptors (poster once, every frame live): rotation-aware and fast enough for video.
3. BFMatcher with **Hamming**, `knnMatch` with $k=2$: the right, cheap metric for binary descriptors.
4. Ratio test 0.75: drops ambiguous matches.
5. "Present" if at least $N$ good matches: turns matches into a decision, $N$ tuned on sample frames.
6. Majority vote over a few frames: stops flicker.
7. **Failure**: motion blur or glare removes gradient detail, so too few matches. **Fix**: need the count over several frames and fix the exposure, or use SIFT if accuracy matters more than speed.
:::

## Lab 6 in one line each
Shoot two overlapping photos and one unrelated. SIFT + ratio test. Repeat without the ratio test and count the difference. Stress test: rotate 45°, scale 0.5, brighten 60. Compare SIFT and ORB in matches and time.

::: mcq
Q: A scene is shot from far and from close. Which SIFT step finds the same point at its own size in both?
* searching DoG extrema over position and scale
- rotating to the dominant direction
- normalising the descriptor
- turning it into a 256-bit string
> The scale axis of scale space gives each keypoint its size.
Q: ORB matches look random although the code runs. Most likely cause?
- BFMatcher cannot take ORB
- `knnMatch` needs k = 1
- 0.75 is far too high
* the norm is L2 instead of Hamming
> ORB descriptors are binary.
Q: Why 128 numbers in SIFT?
- 16 × 8 pixels
* 4 × 4 cells times 8 direction bins
- 128 pixel pairs
- 8 × 8 cells times 2 bins
> 16 cells with 8 bins each.
Q: $d_1=0.41$, $d_2=0.45$. Ratio test at 0.75?
- accept, 0.41 is small
* reject, the ratio is 0.91
- accept, the ratio is 1.10
- cannot say
> The second place is almost as close, so it is ambiguous.
:::

=== lec6 | lectures | Lecture 6 | Homographies, cameras, and from light to pixel | Lecture 6, 48 slides
## The 2D transformation ladder
!fig transforms | Each step down allows more, and preserves less.
| Name | DoF | Preserves | Adds |
|---|---|---|---|
| Translation | 2 | orientation, lengths, angles | $t_x,t_y$ |
| Rigid (Euclidean) | 3 | lengths | angle $\theta$ |
| Similarity | 4 | angles | uniform scale $s$ |
| Affine | 6 | parallel lines | any $2\times2$ matrix + translation |
| Projective (homography) | 8 | straight lines only | full $3\times3$, up to scale: $9-1$ |

::: rule Name the warp
1. Same size? **Rigid.** 2. Same shape, size changed? **Similarity.** 3. Opposite sides still parallel? **Affine.** 4. Otherwise **projective.** Always choose the simplest model that fits.
:::

## Homogeneous coordinates
Translation is an addition, so it cannot be a $2\times2$ matrix product. Append a 1: $(x,y)\to(x,y,1)$. Now every transform is one $3\times3$ matrix and a chain of warps is a matrix product.
$$\begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix}\begin{bmatrix}x\\y\\1\end{bmatrix}=\begin{bmatrix}x+t_x\\y+t_y\\1\end{bmatrix}$$
- $(x,y,w)$ means the point $(x/w,\,y/w)$. Every multiple is the same point.
- The division by $w$ is where **perspective** lives. Affine maps keep $w=1$, homographies do not.

::: ex Apply a homography {Lecture 6, example 1}
$H=\begin{bmatrix}2&1&0\\0&2&4\\0&0.5&1\end{bmatrix}$, point $p=(6,2)$. Find the image point. Is $H$ affine?
---
1. $x'=2(6)+1(2)+0=14$
2. $y'=0(6)+2(2)+4=8$
3. $w'=0(6)+0.5(2)+1=2$
4. Divide: $(14/2,\,8/2)=(7,4)$
5. **Not affine**: the bottom row is $[0\;0.5\;1]$, not $[0\;0\;1]$. Forgetting the division gives $(14,8)$, twice the right answer.
:::

## When one homography is valid
!fig homography | The only two situations where one H relates two photos.
1. **A planar scene** (wall, page, pitch), seen from any two viewpoints.
2. **A camera that only rotates** about its centre. This is your panorama.

If the camera moves sideways and the scene has depth, near and far points shift by different amounts (**parallax**) and **no single H exists**.

::: rule Counting
$H$ has 9 entries but only **8 degrees of freedom** ($H$ and $2H$ are the same map). Each point pair gives **2 equations**, so you need at least **4 correspondences** (no three on a line).
:::

## RANSAC
!fig ransac | A random pair, count the inliers, keep the winner.
Least squares uses every match, so 5 to 10% outliers drag the fit away. RANSAC lets good matches **vote**.
1. Sample the minimal set at random (4 matches for $H$).
2. Fit the model.
3. Count **inliers**: matches with error below $\tau$ (about 1 to 3 px).
4. Repeat $N$ times and keep the model with most inliers.
5. Refit using **all** its inliers.

Outliers are not averaged in, they are outvoted.

::: rule Panorama pipeline
SIFT keypoints → match + ratio test → RANSAC gives $H$ → **inverse warp** → blend the seam → panorama.
What flows: descriptors → candidate pairs → inliers and $H$ → pixels on a shared canvas → blended image.
:::
```python
H, mask = cv2.findHomography(src, dst, cv2.RANSAC, 3.0)
print(int(mask.sum()), 'of', len(mask))    # inliers
```
::: watch Read the inlier count
11 inliers of 180 (6%) means almost nothing agrees with $H$. The matrix is probably wrong. Look at `drawMatches` before you blame the warp.
:::

## The camera matrix
$$P=K\,[R\,|\,t]$$
!fig camera | World, camera, pixel.
$$K=\begin{bmatrix}f_x&0&c_x\\0&f_y&c_y\\0&0&1\end{bmatrix}$$
- **$K$, intrinsics**: what is *inside* the camera. $f_x,f_y$ are focal lengths **in pixels**: $f[\text{mm}]$ divided by pixel size. $(c_x,c_y)$ is the principal point, near the image centre. Skew is about 0.
- **$[R|t]$, extrinsics**: where the camera stands and looks. 3 rotations + 3 translations = 6 DoF. Changes with every shot.
- $K$ does not change when the camera moves. It changes when you **zoom**.

::: ex Focal length in pixels and field of view {Lecture 6, example 2}
A photo is 4000 px wide. A 15 cm object at 80 cm appears 600 px wide. The real focal length is 4.8 mm. Find $f_x$, the pixel pitch and the horizontal field of view.
---
1. $\dfrac{f_x}{Z}=\dfrac{w}{W}$, so $f_x=\dfrac{600\times80}{15}=3200$ px
2. Pitch $=\dfrac{4.8\text{ mm}}{3200}=0.0015\text{ mm}=1.5\ \mu\text{m}$
3. $\text{FOV}=2\arctan\dfrac{4000}{2(3200)}=2\arctan(0.625)=2(32^\circ)=64^\circ$
:::
::: ex Same idea, quiz numbers {Quiz 2, Q6}
A 20 cm object at 100 cm appears 400 px wide. Find $f_x$ with its unit.
---
1. $f_x=\dfrac{400\times100}{20}=2000$ **pixels** (never millimetres)
:::

### Calibration with a chessboard
1. A flat board whose geometry you know exactly.
2. Detect the inner corners to sub-pixel accuracy (`cv2.findChessboardCorners`).
3. Each photo gives a homography from board to image, which constrains $K$.
4. 10 to 20 **varied** views, tilted and near the corners: `cv2.calibrateCamera` returns $K$, distortion, and $[R|t]$ per view.

**Reprojection error (RMS)** is the average pixel distance between predicted and detected corners. Below 1 px is good. Views that all face the board squarely are nearly the same homography, so $K$ is poorly fixed and the RMS stays high.

## The sensor: photons and noise
Photons → electrons → amplify (**ISO**) → number.
::: rule Signal to noise
$$\text{SNR}=\frac{S}{\sqrt{S+\sigma^2}}$$
**Shot noise** is $\sqrt S$ because light itself is random. **Read noise** $\sigma$ is the electronics' floor and wins in the dark. **More light** (longer exposure, bigger aperture) raises SNR. **More ISO does not**: it amplifies signal and noise together. A full photosite saturates and the highlight is lost.
:::

## Bayer mosaic and demosaicing
!fig bayer | RGGB: each photosite measures one colour only.
- One colour filter per photosite, green twice (the eye is most sensitive to green).
- **Demosaicing** interpolates the 2 missing values, so **two thirds of the colour numbers are computed**, not measured.
- Artefacts: zippering and false-colour moiré.

## White balance
The sensor records illuminant times reflectance. Divide the light out per channel.
- **Gray World**: assume the average of the scene is neutral and scale R, G, B to equal means. Fails when the scene really is one colour (a red brick wall turns gray).
- **White Patch**: assume the brightest patch is white. Fails on clipped highlights.

## Gamma
!fig gamma | Stored code against real light.
::: rule Codes are not light
$$\text{code}\approx\text{light}^{1/2.2}\qquad\text{light}\approx\left(\frac{\text{code}}{255}\right)^{2.2}$$
Code 100 is about 0.13 of full light, code 200 about 0.59. So pixel 200 got $2^{2.2}\approx4.6$ times the light of pixel 100, not twice.
:::
**Blend and average in linear light**: linearise, average, re-encode.

::: ex Blend two pixels the right way {Lecture 6, example 4}
Neighbouring sRGB codes 60 and 180, $\gamma=2.2$. (a) Convert to linear light. (b) How many times more light did the bright one get? (c) Average them 50/50 by codes and by light. Which is physically right?
---
1. (a) $(60/255)^{2.2}=0.235^{2.2}=0.041$ and $(180/255)^{2.2}=0.706^{2.2}=0.465$
2. (b) $0.465/0.041=11.2$ times (also $3^{2.2}$), far more than the 3 times the codes suggest
3. (c) By codes: $(60+180)/2=120$
4. By light: $(0.041+0.465)/2=0.253$, then $0.253^{1/2.2}=0.536$, times 255 is **137**
5. The light average, 137, is right.
:::

## Dynamic range and HDR
The real world has a far wider range of brightness than one exposure can record, so something clips.
1. **Bracket**: shoot at $-2,\,0,\,+2$ EV.
2. **Linearise** (undo gamma).
3. **Merge** with weights into a radiance map.
4. **Tone-map** back to 8 bits.

## From RAW to JPEG
!fig isp | The hidden pipeline inside every camera.
RAW → subtract black level → **demosaic** → **white balance** → colour matrix → **gamma** → sharpen + JPEG.
White balance and blending belong in **linear** space, so before gamma. RAW is linear, 12 to 14 bits. JPEG is lossy, pretty and non-linear.

::: rule Diagnose the stage: name the stage, the mechanism, the fix
| Symptom | Stage | Fix |
|---|---|---|
| coloured speckles at dusk | sensor: few photons, high ISO amplifies shot and read noise | longer exposure, lower ISO, average frames |
| wrong colours under pink grow-lights | white balance mis-guesses the light | gray card, correct in linear space |
| dark muddy band where two photos overlap | codes were blended, not light | linearise, blend, re-encode |
| pure white leaf beside a bright door | dynamic range: the sensor saturated | lower the exposure or merge an HDR bracket |
| stitched image explodes, 9 inliers of 160 | $H$ fitted to bad matches | better overlap and texture, stricter ratio test, minimum inlier count |
| calibration RMS 2.3 px, board always square-on | nearly identical views | 15 to 20 tilted views in all corners |
:::

## Labs 7, 8 and 9 in one line each
Lab 7: panorama from two photos taken by rotating (about 40% overlap). Lab 8: calibrate your phone with 15 to 20 chessboard photos and undistort. Lab 9: a mini camera pipeline from RAW (black level 64, white level 16383), demosaic, Gray World, gamma.

::: mcq
Q: Which shapes can an affine map make from a square?
- only a parallelogram
* a parallelogram and a rotated square, but not a trapezoid
- only a trapezoid
- all of them
> Affine keeps parallel sides parallel. A trapezoid needs a projective map.
Q: You step 3 m sideways between two street photos. One H fits the far buildings but the parked cars ghost. Why?
- the RANSAC tolerance is too high
* the camera moved, so near and far points have parallax
- too few matches
- K changed
> No single homography exists. More matches cannot fix geometry.
Q: The bottom row of H is [0 0 1]. So...
- H is a pure translation
* w' = 1 for every point: no perspective, the map is affine
- H is a rotation
- H is singular
> Translation and rotation are only special cases.
Q: You zoom from 1× to 2× without moving. What changes?
* fx doubles, [R|t] stays
- fx stays, [R|t] changes
- both change
- neither changes
> Zoom changes the focal length, so K. The pose is the same.
Q: A 12-MP RGGB sensor gives a 12-MP RGB photo with 36 M numbers. How many were measured?
- 36 M
- 24 M
* 12 M
- 6 M
> One value per photosite. The other two thirds are interpolated.
Q: Codes 100 and 150 with γ = 2.2. How many times more light did the brighter pixel get?
- 1.5
- 4.6
* 2.4
- 2.2
> $1.5^{2.2}=2.44$.
Q: ISO 6400 looks as bright as a long ISO 100 shot, but grainy. Why?
- ISO collects more photons
* ISO amplifies signal and noise together
- ISO opens the aperture
- ISO adds flash light
> Gain comes after the photons are counted.
:::

=== lec7 | lectures | Lecture 7 | Classification, CNNs and transfer learning | Lecture 7, 44 slides
## Why rules fail
A label is a concept, but the input is numbers: a CIFAR-10 image is $32\times32\times3=3072$ values. Viewpoint, light, scale, deformation, occlusion and clutter change all of them. So use data: collect labelled examples, learn the mapping, test on unseen data.

## Train, validation, test
!fig splits | Three sets, three jobs.
- **Train** (60%): fits the weights. The model may memorise it, so never judge on it.
- **Validation** (20%): compares models and tunes hyperparameters ($k$, learning rate $\eta$, $\lambda$, epochs).
- **Test** (20%): touched **once**, for the honest number.

One **epoch** is one full pass over the training images. If you tune on the test set, information leaks and the real accuracy will be lower than you report.

## Baseline: k nearest neighbours
Training = store all images. Prediction = find the $k$ closest (L1 or L2 on raw pixels) and vote.
- $k=1$ memorises noise. A huge $k$ oversmooths. Choose $k$ on validation.
- On CIFAR-10 kNN gets about 35 to 40% (chance is 10%). Pixel distance is blind to meaning: shift a cat 3 px and it is "far" from itself.
- Always report a baseline. It shows what your fancy model adds.

## Linear classifier
$$s=Wx+b$$
Each row of $W$ is one **template** for one class. The biggest score wins.

::: ex Scores for one tiny image {Lecture 7}
$x=[56,231,24,2]^T$, $W=\begin{bmatrix}0.2&-0.5&0.1&2.0\\1.5&1.3&2.1&0\\0&0.25&0.2&-0.3\end{bmatrix}$, $b=[1.1,\,3.2,\,-1.2]^T$ for cat, dog, ship. The true class is cat.
---
1. Cat: $11.2-115.5+2.4+4+1.1=-96.8$
2. Dog: $84+300.3+50.4+0+3.2=437.9$
3. Ship: $0+57.75+4.8-0.6-1.2=60.75$
4. Dog wins, which is wrong, because $W$ is not trained yet.
:::
::: watch Small slip on the slide
The slide writes the ship score as 61.95. That is the value before adding $b=-1.2$. With $b$ it is 60.75. The winner does not change.
:::
**Parameters** on CIFAR-10: $10\times3072=30{,}720$ weights $+10$ biases $=30{,}730$.
One template per class is not enough: a horse facing left and one facing right blur into a two-headed horse. A neural network learns several templates and combines them.

## Softmax and cross-entropy
::: rule From scores to loss
$$P_i=\frac{e^{s_i}}{\sum_j e^{s_j}}\qquad L=-\ln P(\text{true class})$$
:::
::: ex Loss by hand {Lecture 7}
Scores $[2.0,\,1.0,\,0.1]$, true class is the first. Find $P$ and $L$.
---
1. $e^{2}=7.389,\ e^{1}=2.718,\ e^{0.1}=1.105$, sum $=11.212$
2. $P=[0.66,\,0.24,\,0.10]$
3. $L=-\ln0.66=0.42$
:::
| $P$ of the true class | $L$ | Meaning |
|---|---|---|
| 0.9 | 0.11 | confident and right |
| 0.5 | 0.69 | unsure |
| 0.1 | 2.30 | same as guessing among 10 |
| 0.01 | 4.61 | confident and wrong: big penalty |

## Gradient descent
$$W\leftarrow W-\eta\,\nabla L$$
::: ex One step by hand {Lecture 7}
$L=w^2$, $\nabla L=2w$, start at $w=5$. Take one step with $\eta=0.3$ and one with $\eta=1.1$.
---
1. $\eta=0.3$: $w=5-0.3(10)=2$, $L=4$: down
2. $\eta=1.1$: $w=5-1.1(10)=-6$, $L=36$: up, it overshoots
:::
$\eta$ too small: slow. Too large: the loss grows.

## Neural network
$$s=W_2\max(0,\,W_1x)$$
The hidden layer holds many intermediate templates. **ReLU** is $\max(0,x)$. Without it $W_2W_1$ collapses into one linear map. A class sitting inside a ring of another class cannot be split by a line (54%), but a 2-layer net gets 100%.

## Read the curves
!fig curves | Name the disease, then the cure.
| Problem | Signs | Cure |
|---|---|---|
| **Overfitting** | train high, validation much lower or falling | more data, augmentation, weight decay $\lambda$, dropout, early stopping |
| **Underfitting** | both low, no gap | bigger model, better features, train longer |
| **Diverged** | loss goes up | lower $\eta$ (divide by 10), normalise inputs, clip gradients |

## Evaluation beyond accuracy
!fig confusion | Rows are the truth, columns are the prediction.
::: rule Precision and recall
$$\text{precision}=\frac{TP}{TP+FP}\qquad\text{recall}=\frac{TP}{TP+FN}\qquad\text{accuracy}=\frac{TP+TN}{\text{all}}$$
Precision: how much can I trust an alarm? Recall: how many real cases did I catch? Lower the threshold: more alarms, higher recall, lower precision.
:::
::: ex Four-class confusion matrix {Lecture 7}
100 images per class. Rows are truth, in the order cat, dog, car, ship: cat (62, 28, 6, 4), dog (24, 66, 6, 4), car (3, 2, 86, 9), ship (2, 1, 10, 87). Find the accuracy, and precision and recall for cat.
---
1. Accuracy $=\dfrac{62+66+86+87}{400}=\dfrac{301}{400}=75.25\%$
2. Cat: $TP=62$, $FN=28+6+4=38$, $FP=24+3+2=29$, $TN=400-129=271$
3. Precision $=62/91=0.68$, recall $=62/100=0.62$
4. Most errors flow between cat and dog.
:::
::: ex Defect detector {Lecture 7, example 1}
2000 parts, 80 really defective. $TP=60,\ FN=20,\ FP=40,\ TN=1880$. (a) Accuracy. (b) Precision and recall. (c) A model that always says OK. (d) A missed defect reaches a customer: which metric matters, and how do you move the threshold?
---
1. (a) $(60+1880)/2000=97\%$
2. (b) Precision $60/100=0.60$, recall $60/80=0.75$
3. (c) $1920/2000=96\%$ accuracy, recall 0. Accuracy lies when classes are imbalanced.
4. (d) **Recall.** Lower the threshold and accept more false alarms.
:::

## Why flat vectors fail on images
- They **ignore locality**: pixel (5,5) and (5,6) become unrelated inputs.
- They **explode parameters**: $200\times200\times3\to1000$ units needs 120 million weights. A conv layer with 64 kernels of $3\times3\times3$ needs 1,792.
- They have **no shift handling**: a cat moved 10 px meets completely different weights.

The convolution layer fixes all three: **local, shared weights, shift-equivariant** (move the object and the feature map moves with it).

## The convolution layer
- A kernel is 3D: $F\times F\times C_{in}$. It spans the full input depth and slides over space.
- One kernel gives one activation map. $K$ kernels give $K$ output channels.
- In Lecture 2 humans designed the kernels. Here the network learns them, and the first layer rediscovers edge and colour detectors.

::: rule Output size
$$\text{out}=\left\lfloor\frac{N-F+2P}{S}\right\rfloor+1$$
$N$ input size, $F$ kernel, $P$ padding on each side, $S$ stride. "Same" padding: $P=\frac{F-1}2$ with $S=1$.
:::
| Input 32×32 | $F$ | $P$ | $S$ | Out |
|---|---|---|---|---|
| | 5 | 0 | 1 | 28 |
| | 3 | 1 | 1 | 32 |
| | 3 | 1 | 2 | 16 |
| | 7 | 0 | 3 | 9 |

For $N=7,F=3$: stride 1 gives 5, stride 2 gives 3, stride 3 gives 2.33, which does not fit.

::: rule Counting parameters
$$\text{conv: }(F\cdot F\cdot C_{in}+1)\cdot K\qquad\text{dense: }(n_{in}+1)\cdot n_{out}$$
The $+1$ is the bias. Pooling, flatten and ReLU have **0**. BatchNorm has 4 per channel, 2 of them learnable.
:::
!fig cnn | The lab network: size shrinks, channels grow.
| Layer | Output | Parameters |
|---|---|---|
| input | 32×32×3 | 0 |
| conv 3×3, 32 kernels | 32×32×32 | $(3\cdot3\cdot3+1)32=896$ |
| pool 2×2 | 16×16×32 | 0 |
| conv 3×3, 64 kernels | 16×16×64 | $(3\cdot3\cdot32+1)64=18{,}496$ |
| pool 2×2 | 8×8×64 | 0 |
| flatten | 4096 | 0 |
| dense 128 | 128 | $(4096+1)128=524{,}416$ |
| dense 10 | 10 | $(128+1)10=1{,}290$ |

Total 545,098. The first dense layer holds 96% of them.

::: ex Size and parameters of a conv layer {Lecture 7, example 2}
Input $64\times64\times3$, 16 kernels of $5\times5$, stride 1, padding 2. (a) Output size. (b) Parameters. (c) Weights of a dense layer with the same number of outputs. (d) Output with stride 2.
---
1. (a) $(64-5+4)/1+1=64$, so $64\times64\times16$
2. (b) $(5\cdot5\cdot3+1)16=76\times16=1{,}216$
3. (c) Inputs 12,288, outputs 65,536: about **805 million** weights
4. (d) $\lfloor63/2\rfloor+1=32$, so $32\times32\times16$
:::
::: ex Quiz numbers {Quiz 2, Q7}
$48\times48\times3$ image, 8 kernels of $5\times5$, stride 1, no padding.
---
1. Size: $48-5+1=44$, so $44\times44\times8$
2. Parameters: $(5\cdot5\cdot3+1)8=608$
:::

## Pooling and the usual pattern
!fig pool | Keep the biggest value of each 2 × 2 window.
Max-pool $2\times2$ halves the size, gives a little shift tolerance, and has 0 parameters.
$$[\text{CONV}\to\text{ReLU}\to\text{POOL}]\times n\to\text{flatten}\to\text{dense}\to\text{scores}$$
Spatial size goes down while channels go up: from "exactly where" to "what is present".

## Transfer learning
!fig transfer | Freeze what was learned from millions of images, train a small new head.
- **Backbone**: pretrained layers that turn an image into features. Early layers (edges, textures) are universal.
- **Head**: the small final layer for your classes.
- Recipe: pretrained backbone, remove the old head, add a new one, train only the head. With more data, fine-tune the top blocks with a tiny $\eta$.
- Do not train from scratch on a small dataset.

::: ex The new head {Lecture 7, example 3}
A frozen MobileNetV2 (about 2.26 M parameters) ends in 1280 numbers. You add Dense(5) for 5 flower classes and have 200 photos. (a) How many parameters are trained? (b) Compare with a 545,098-parameter CNN from scratch. (c) Strategy and learning rate. (d) When is training from scratch justified?
---
1. (a) $(1280+1)5=6{,}405$. The frozen part adds nothing.
2. (b) From scratch: about 2,700 parameters per image, it memorises. The head has about 32 per image and uses features learned from 1.2 M images.
3. (c) Freeze the backbone, train the head with $\eta\approx10^{-3}$. Fine-tune later only with $\eta\le10^{-4}$.
4. (d) A very large dataset, or data unlike ImageNet (radar, spectrograms, 1D signals).
:::
::: ex Curve clinic {Lecture 7, practice}
P: train 99.5%, validation peaks near 71% at epoch 8 then falls. Q: train 54%, validation 52%. R: both losses grow every epoch. Diagnose each and give two cures. What do you do with epoch 8?
---
1. P **overfits**: more data or augmentation (memorising stops paying), weight decay or dropout (limits capacity).
2. Q **underfits**: a bigger model or better features, train longer or tune $\eta$.
3. R **diverged**: lower $\eta$ about 10 times, normalise inputs or clip gradients.
4. Use epoch 8 as the checkpoint: early stopping. Validation flat while training loss still falls means it is starting to memorise.
:::
::: ex Design: circuit-board inspection {Lecture 7, practice}
A conveyor camera must flag defective boards. 700 labelled photos, 10% defective, 3 defect types. CPU only, under 200 ms per board, and a missed defect is expensive.
---
1. **Capture**: fixed camera and lights, locked exposure.
2. **Pre-process**: crop the board, normalise, resize but keep small defects visible.
3. **Baseline**: difference to a golden image, or a linear classifier.
4. **Model**: small pretrained CNN (MobileNet size), freeze, then fine-tune the top only if needed. 700 photos cannot train a CNN from scratch.
5. **Imbalance**: augmentation (flips, small shifts, brightness) and class weights.
6. **Speed**: small network, resized input, quantisation if needed.
7. **Evaluation**: stratified split about 70/15/15 **by board**, tune $\eta$ and the threshold on validation, test once. Report recall first, then precision and the confusion matrix. "Always OK" already scores 90% accuracy with recall 0.
:::

## Labs 10 and 11 in one line each
Lab 10: kNN, softmax and a 2-layer net on CIFAR-10, learning-rate clinic, confusion matrix. Lab 11: build the CNN above, verify 896 by hand, read the curves, add augmentation, then transfer with MobileNetV2.

::: mcq
Q: You tuned 50 settings on the test set and kept the best, 91%. In use the accuracy will be...
- exactly 91%
* likely lower
- likely higher
- cannot change
> The test set was used for choosing, so its number is optimistic.
Q: A model flags 50 of 1000 patients. 15 of them are truly ill, and 20 are ill in total. Precision and recall?
- 0.30 and 0.30
* 0.30 and 0.75
- 0.75 and 0.30
- 0.96 and 0.75
> $15/50=0.30$ and $15/20=0.75$.
Q: 20 of 1000 patients are ill. The model says healthy to everyone. So...
- 98% accuracy, excellent
* 98% accuracy but 0% recall for the ill
- 2% accuracy
- it did not overfit
> Accuracy hides the failure on the rare class.
Q: Why does a conv layer need far fewer parameters than a dense one?
- it has no biases
- it is used on small images only
* the same small kernel is reused at every position
- ReLU zeroes its weights
> Weight sharing.
Q: 7×7 input, 3×3 kernel, stride 2, no padding. Output?
- 5×5
* 3×3
- 4×4
- 2×2
> $(7-3)/2+1=3$.
Q: 16 kernels of 3×3 on an input with 8 channels, with biases. Parameters?
- 1,152
* 1,168
- 160
- 144
> $(3\cdot3\cdot8+1)16=1168$. 1,152 forgets the biases.
Q: 300 labelled photos and an ImageNet backbone. Best strategy?
- train from scratch
* freeze the backbone and train a new head
- fine-tune everything with η = 0.1
- kNN on raw pixels
> Small data: freeze. A large η would wreck the pretrained features.
:::

=== sheet1a | sheets | Practice Sheet 1: questions 1 to 40 | Every multiple-choice idea with its answer | CSE381 Practice Sheet 1, part 1
Tap a question to see the answer. Cover the answer, say it, then check.

::: qa
Q: 1. A dark patch on a road: black asphalt, or light concrete in shadow? Why can't one photo decide?
A: The pixel value is roughly **reflectance times illumination**. Many combinations give the same number, so going backwards is ambiguous.
Q: 2. Graphics against vision in one sentence?
A: Graphics solves the **forward** problem (scene to image). Vision attempts the **inverse** one (image to scene).
Q: 3. A 1 m object at 10 m and a 2 m object at 20 m?
A: Same image size, $0.1f$. Depth is lost, so one picture cannot separate them.
Q: 4. What does shape (480, 640, 3) mean?
A: 640 wide, 480 tall, 3 channels, origin top-left, $y$ grows downward.
Q: 5. `imread` then `plt.imshow` without conversion?
A: Red and blue are swapped: OpenCV gives BGR, Matplotlib expects RGB. Use `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`.
Q: 6. Global equalization of a night photo that is 95% nearly black?
A: The CDF rises almost vertically over the dark levels, so they are spread wide and **sensor noise becomes visible gray grain**.
Q: 7. Convolution against correlation?
A: Convolution flips the kernel first. `cv2.filter2D` is correlation. Same result for symmetric kernels.
Q: 8. A $15\times15$ Gaussian: multiplications per pixel?
A: Direct $15^2=225$, separable $2\cdot15=30$.
Q: 9. Window 12, 15, 14, 255, 13, 16, 0, 15, 14: median and mean?
A: Median 14, mean $354/9\approx39.3$. The two outliers drag the mean, not the rank.
Q: 10. `filter2D` with a kernel whose only 1 is to the **right** of centre. A bright pixel at (5,5) goes where?
A: To (5,4): the content shifts **left**, because $out(r,c)=img(r,c+1)$. A true convolution would shift it right.
Q: 11. A pattern with 25 cycles/cm: largest safe pixel spacing?
A: $f_s\ge50$ samples/cm, so at most $0.02$ cm. Using 0.04 cm is the classic mistake.
Q: 12. Why an anti-aliasing filter before sampling?
A: To remove frequencies the new rate cannot represent, before they fold into false low ones.
Q: 13. Why low-pass before downsampling?
A: Same reason: to stop high frequencies aliasing into low ones.
Q: 14. $640\times480$ after three `pyrDown`?
A: $320\times240\to160\times120\to80\times60$. NumPy shape (60, 80).
Q: 15. What does a Laplacian level hold?
A: $L_i=G_i-\text{expand}(G_{i+1})$: the detail lost between two scales.
Q: 16. `img[::2, ::2]` as a pyramid level?
A: No blur first, so moiré and false patterns can appear. Use `cv2.pyrDown`.
Q: 17. Purpose of non-maximum suppression in Canny?
A: Thin the thick gradient ridges to one-pixel edges.
Q: 18. One edge pixel in the Hough accumulator?
A: A sinusoid $\rho=x_0\cos\theta+y_0\sin\theta$, one vote per $\theta$ column.
Q: 19. The lane detector also finds hundreds of segments on the horizon, bonnet and fences. Best fix?
A: Mask the edge map with a trapezoidal **road ROI** before Hough. The camera is fixed, so the road area is known.
Q: 20. Eigenvalues 850 and 790?
A: Both large and similar: a **corner**, good to track.
Q: 21. Does `cornerHarris` crash on a `uint8` gray image?
A: No. It accepts 8-bit or float single-channel images.
Q: 22. A 1.8 m person at 12 m, $f=6$ mm?
A: $6\times1.8/12=0.9$ mm.
Q: 23. Why HSV for a yellow safety line by day and night?
A: Hue mostly separates colour from brightness, so one hue range works. OpenCV 8-bit hue is 0 to 179, yellow about 20 to 35.
Q: 24. `convertScaleAbs` with alpha 1.5, beta 20 on 100 and 200?
A: 170, and 320 which **saturates** at 255.
Q: 25. A $4\times4$ image, levels 0 to 3, counts 4, 8, 2, 2. Where does level 1 go after equalization?
A: $\text{CDF}(1)=12/16=0.75$, $3(0.75)=2.25\to2$. (Level 0 goes to 1, levels 2 and 3 go to 3.)
Q: 26. Kernel size for a Gaussian with $\sigma=2$?
A: $6\sigma+1=13$, so $13\times13$. It holds about 99.7% of the weight.
Q: 27. Formula for unsharp masking?
A: $f+\lambda\,(f-G*f)$: add the detail back.
Q: 28. Box filter with zero padding on a uniform image of 200?
A: The border darkens: corner $200\cdot4/9\approx89$, edge $200\cdot6/9\approx133$.
Q: 29. Keep only a small central disc of the shifted FFT?
A: A low-pass filter: blurred result, maybe with ringing. A Gaussian mask avoids the ringing.
Q: 30. Why does a hybrid image change with distance?
A: Far away the eye cannot resolve fine detail, so only the low frequencies of image A remain.
Q: 31. $G_x=30$, $G_y=40$?
A: Magnitude 50, angle $\text{atan2}(40,30)=53.1^\circ$.
Q: 32. `cv2.Canny(img, 100, 105)`?
A: Fragmented edges. The weak band is too narrow for hysteresis. Use a 2:1 to 3:1 ratio.
Q: 33. Raising the `HoughLinesP` threshold from 30 to 150?
A: Fewer lines: only those with at least 150 votes.
Q: 34. Why is a simple Hough circle search with unknown radius expensive?
A: Three parameters $(x_0,y_0,r)$ need a 3D accumulator. `HOUGH_GRADIENT` votes only along each pixel's gradient direction.
Q: 35. Which change loses Harris corners: rotate, add 20, mirror, enlarge 3 times?
A: Enlarging. Harris is not scale-invariant.
Q: 36. Shi-Tomasi with $\min(\lambda)>100$: (400, 150), (900, 4), (90, 85)?
A: Only the first passes (minimum 150).
Q: 37. A long straight edge moves behind a small round hole. What motion can you measure?
A: Only the part **perpendicular** to the edge: the aperture problem.
Q: 38. $M=\begin{bmatrix}120&0\\0&5\end{bmatrix}$, $k=0.04$?
A: $\det=600$, trace $=125$, $R=600-0.04(15625)=-25<0$: **edge**.
Q: 39. `img[200:300, 100:400]` of a (480, 640, 3) image?
A: Shape (100, 300, 3).
Q: 40. What do you need for exact reconstruction from a Laplacian pyramid?
A: All Laplacian levels **and** the coarsest Gaussian level.
:::

=== sheet1b | sheets | Practice Sheet 1: calculations | The 11 numerical problems, solved step by step | CSE381 Practice Sheet 1, part 2
::: q 1. Gaussian against median on a noise spike
Patch $\begin{bmatrix}10&20&30\\40&255&60\\70&50&90\end{bmatrix}$, kernel $\frac1{16}\begin{bmatrix}1&2&1\\2&4&2\\1&2&1\end{bmatrix}$. (a) Gaussian output at the centre. (b) $3\times3$ median. (c) Which is closer to the true neighbourhood?
---
1. Row sums: $10+2(20)+30=80$, then $2(40)+4(255)+2(60)=1220$, then $70+2(50)+90=260$
2. (a) $1560/16=\mathbf{97.5}$
3. (b) Sorted: 10, 20, 30, 40, **50**, 60, 70, 90, 255. Median $=\mathbf{50}$
4. (c) The median. The spike drags a weighted average up, but barely moves a rank.
:::
::: q 2. Sobel on a horizontal ramp
Three identical rows $[90,\,60,\,30]$. Find $G_x$, $G_y$, magnitude and orientation at the centre.
---
1. $G_x=(30+2\cdot30+30)-(90+2\cdot90+90)=120-360=\mathbf{-240}$
2. $G_y=$ bottom row minus top row $=240-240=\mathbf{0}$
3. $|G|=240$
4. $\theta=\text{atan2}(0,-240)=180^\circ$: the gradient points **left**, toward the brighter columns. The edge is **vertical**.
:::
::: q 3. Canny hysteresis
After NMS, with $T_{low}=30$, $T_{high}=65$, 8-connectivity: row 1 has 66 in column 3. Row 2 has 44 in column 2 and 29 in column 5. Row 3 has 31 in column 1 and 38 in column 4. Row 4 has 17 in column 5. (a) Classify. (b) Final edge. (c) Why is 31 kept and the larger 38 not?
---
1. Strong: 66. Weak: 44, 31, 38. Discarded: 29, 17.
2. 44 touches 66 diagonally: kept. 31 touches the kept 44: kept. 38 touches nothing kept: dropped.
3. Final edge: **66, 44, 31**
4. Hysteresis keeps weak pixels for their **connection**, not their size.
:::
::: q 4. Hough votes for a vertical line
Edge pixels $(5,1),(5,3),(5,6)$. (a) $\rho$ at $0^\circ$ and $90^\circ$. (b) Which cell wins? (c) Where does a noisy pixel $(2,2)$ vote at $0^\circ$? (d) Why not $y=mx+b$?
---
1. $\theta=0^\circ$: $\rho=x=5,5,5$. $\theta=90^\circ$: $\rho=y=1,3,6$.
2. Cell $(0^\circ,5)$ gets 3 votes: the vertical line $x=5$.
3. $(2,2)$ gives $\rho=2$, another cell. The peak is untouched.
4. A vertical line has $m\to\infty$. In $(\rho,\theta)$ it is simply $(5,0^\circ)$.
:::
::: q 5. Harris from eigenvalues
(a) Classify (410, 380), (12, 10), (640, 22), (5, 300). (b) With $k=0.05$, find $R$ for (64, 36) and (300, 5).
---
1. (a) Corner, flat, edge, edge
2. (b) $\det=2304$, trace $=100$: $R=2304-0.05(10000)=\mathbf{+1804}$, corner
3. $\det=1500$, trace $=305$: $R=1500-0.05(93025)=\mathbf{-3151.25}$, edge
:::
::: q 6. Separable Gaussian
Patch $\begin{bmatrix}8&16&24\\16&32&48\\24&48&96\end{bmatrix}$ with $\frac1{16}[1\,2\,1;\,2\,4\,2;\,1\,2\,1]$. (a) Direct result. (b) Row pass then column pass with $\frac14[1\,2\,1]$. (c) $K=7$ on a $1000\times1000$ image: multiplications? (d) $\sigma=3$: kernel size and saving?
---
1. (a) Rows: $8+32+24=64$, $32+128+96=256$, $24+96+96=216$. Sum $536/16=\mathbf{33.5}$
2. (b) Row pass: $64/4=16$, $(16+64+48)/4=32$, $(24+96+96)/4=54$
3. Column pass: $(16+2\cdot32+54)/4=134/4=\mathbf{33.5}$. Same, because the kernel is an outer product (rank 1).
4. (c) Direct $49$ per pixel, 49 million. Separable $14$ per pixel, 14 million: 3.5 times fewer.
5. (d) $6(3)+1=19$. $361/38\approx9.5$ times fewer. The saving grows with $K$.
:::
::: q 7. Histogram equalization, 3-bit image
Rows of a $4\times4$ image: 2 2 3 3 / 2 2 3 4 / 2 3 4 4 / 4 5 5 5. (a) Histogram. (b) CDF and mapping $s=\text{round}(7\cdot\text{CDF})$. (c) New image. (d) How many levels, and what does that tell you?
---
1. (a) Level 2: 5, level 3: 4, level 4: 4, level 5: 3 (total 16)
2. (b) CDF: $5/16,\,9/16,\,13/16,\,16/16$. Times 7: 2.19, 3.94, 5.69, 7. So $2\to2,\;3\to4,\;4\to6,\;5\to7$
3. (c) 2 2 4 4 / 2 2 4 6 / 2 4 6 6 / 6 7 7 7
4. (d) Still **4 levels**. Equalization only remaps (range 2 to 5 becomes 2 to 7). It adds no information, and on a noisy image it amplifies the noise.
:::
::: q 8. Pyramid and pre-filter
A $1024\times768$ image goes through `pyrDown` until the smaller side is at most 50. (a) Sizes and number of levels. (b) Total pixels against level 0. (c) The pre-filter is $\frac1{16}[1\,4\,6\,4\,1]$. A row reads 10, 10, 90, 10, 10. Filtered centre? (d) What does this show?
---
1. (a) $1024\times768\to512\times384\to256\times192\to128\times96\to64\times48$: **5 levels** (0 to 4)
2. (b) $786432+196608+49152+12288+3072=1{,}047{,}552\approx\mathbf{1.33}$ times level 0
3. (c) $(10+40+540+40+10)/16=640/16=\mathbf{40}$. Without the filter you would keep 90.
4. (d) Without low-pass filtering the spike is either kept at full strength or lost, depending on where you sample: aliasing. Filtering spreads its energy over the neighbours.
:::
::: q 9. A diagonal edge, Sobel then NMS
Patch $\begin{bmatrix}10&10&10\\10&10&60\\10&60&60\end{bmatrix}$. (a) $G_x,G_y$. (b) Magnitude and angle. (c) The two neighbours along the gradient have magnitudes 190 and 205. Does the centre survive? And with 190 and 230? (d) Edge direction?
---
1. (a) $G_x=(10+120+60)-(10+20+10)=190-40=\mathbf{150}$, $G_y=(10+120+60)-(10+20+10)=\mathbf{150}$
2. (b) $|G|=150\sqrt2=\mathbf{212.1}$, $\theta=45^\circ$: toward the bright bottom-right
3. (c) $212.1>190$ and $212.1>205$: **survives**. With 230: $212.1<230$: **suppressed**.
4. (d) Perpendicular to the gradient: along $135^\circ$, from bottom-left to top-right.
:::
::: q 10. Harris from the full matrix
$M=\begin{bmatrix}a&b\\b&d\end{bmatrix}$ for three windows: (i) $[100\;60;\,60\;100]$, (ii) $[90\;90;\,90\;90]$, (iii) $[3\;1;\,1\;2]$. $k=0.05$. (a) Eigenvalues with $\lambda=\frac{a+d}2\pm\sqrt{(\frac{a-d}2)^2+b^2}$. (b) $R$. (c) Label: corner if $R>1000$, edge if $R<-500$, else flat. (d) Which one is a perfect straight edge?
---
1. (a) (i) $100\pm60=160,40$. (ii) $90\pm90=180,0$. (iii) $2.5\pm\sqrt{0.25+1}=3.62,1.38$
2. (b) (i) $6400-0.05(200)^2=\mathbf{+4400}$. (ii) $0-0.05(180)^2=\mathbf{-1620}$. (iii) $5-0.05(25)=\mathbf{+3.75}$
3. (c) **Corner, edge, flat.** The last $R$ is positive but tiny, so the sign alone is not enough: use a threshold.
4. (d) (ii): all gradients point one way (rank 1), $\lambda_2=0$. Sliding along the edge changes nothing: the aperture problem.
:::
::: q 11. Can the camera see the lane paint?
$f=8$ mm, pixel pitch 4 µm, stripe width 0.15 m. (a) Width in pixels at 20 m and 60 m. (b) Distance at which the stripe is still 3 px. (c) Dashes repeat every 0.30 m. How far without aliasing (2 px per period)? (d) Each frame is first downsampled 4 times. Redo (b).
---
1. (a) $8(0.15)/20=0.06$ mm $=60$ µm $=\mathbf{15}$ px. At 60 m: 20 µm $=\mathbf{5}$ px.
2. (b) $\dfrac{8(0.15)}{Z}\ge3(0.004)$, so $Z\le1.2/0.012=\mathbf{100}$ m
3. (c) $\dfrac{8(0.30)}{Z}\ge2(0.004)$, so $Z\le2.4/0.008=\mathbf{300}$ m
4. (d) Effective pitch 16 µm: $Z\le1.2/0.048=\mathbf{25}$ m. Downsampling by 4 cuts the range by 4, so keep full resolution for the far field.
:::

=== sheet1c | sheets | Practice Sheet 1: pipeline design | Eight scenarios with stages, reasons, failure and fix | CSE381 Practice Sheet 1, part 3
::: rule How the design question is marked
- **(a) Stages**: an ordered chain of **at least 4** sensible stages, each naming the technique, with a key parameter where it matters. Unnamed or out of order loses marks.
- **(b) Justify**: one sentence per stage: why it is needed **and** why this technique, tied to a course idea (noise, domain knowledge, voting, invariance, robustness). "Because it is good" earns 0.
- **(c) Failure and fix**: ONE realistic failure of **your** pipeline in **this** setting, plus a concrete fix that addresses it.
:::
| Weak (0 marks) | Strong (full mark) |
|---|---|
| "Use Canny because it detects edges" | "Canny 50/150, because painted lines are strong gradients that survive lighting change, and hysteresis keeps long contours while rejecting isolated noise" |
| "Use deep learning" when only classical tools are allowed | name a classical tool from the lectures |
| "The system may fail sometimes" | "Overpass shadows make near-horizontal edges that vote for false lines, so I reject segments outside the plausible slope range" |

::: tip Building blocks you can reuse
Blur first (derivatives amplify noise) · ROI mask (free accuracy with a fixed camera) · Canny (structure survives lighting change) · Hough voting (tolerates gaps and clutter) · Harris (points you can localise) · vote over frames (cheap robustness)
:::

::: q 1. Ring-road lane detector
A dashcam fixed behind the windscreen must find the left and right lane markings in every frame: bright day, evening glare, overpass shadows.
---
| Stage | Why |
|---|---|
| Gray + Gaussian blur 5×5 | derivatives amplify noise. Colour is not needed for painted lines |
| Canny 50/150 | paint gives strong gradients that survive lighting change. Hysteresis keeps long contours |
| Trapezoid ROI on the road | fixed camera: removes sky, signs, bonnet from the vote |
| HoughLinesP ($\rho=1$, $\theta=\pi/180$, threshold about 40, minLineLength 40, maxLineGap 100) | voting makes segments and bridges the gaps of dashed paint |
| Split by slope sign, average each side | negative = left, positive = right, one stable line per side |
| Smooth over the last N frames | one bad frame does not make the lane jump |

**Failure**: a hard overpass shadow makes strong near-horizontal edges that vote for false lines. **Fix**: reject segments outside $|slope|\approx0.5$ to 2 and keep the last good estimate for up to N frames.
:::
::: q 2. Bubble-sheet grader
A flatbed scan at 300 dpi, upright, 20 questions with 4 bubbles each. Decide which bubble is filled and compare with the key.
---
| Stage | Why |
|---|---|
| Gray + Gaussian 3×3 | scanner noise and paper grain would make false edges and false fill levels |
| HoughCircles (radius limits from the template) | bubble outlines are circles. Voting finds slightly broken ones |
| Sort centres into rows and columns | the layout is a known grid |
| Mean intensity inside each bubble (inner 60% of the radius) | a filled bubble is darker. An area average ignores single noisy pixels |
| Threshold relative to the other bubbles in the row, compare with the key | survives light or dark pencil |

**Failure**: a light or half-erased mark looks almost empty. **Fix**: compare inside the same row and flag rows with zero or several filled bubbles for a human.
:::
::: q 3. Sports-court line finder
A fixed camera sends one frame per second of a glossy futsal court with moving players. Report how many straight court lines are visible and their direction.
---
| Stage | Why |
|---|---|
| Gray + Gaussian blur | floor texture would create false edges |
| Canny | painted lines are sharp, more reliable than colour under changing light |
| ROI polygon drawn once | fixed camera: ignore stands and ceiling lights |
| HoughLines or HoughLinesP | lines are straight. Voting tolerates gaps where players stand |
| Merge peaks close in $(\rho,\theta)$, report count and direction | one painted line gives several nearby peaks |
| Keep only lines seen in most of the last N frames | players move, lines do not |

**Failure**: reflections of ceiling lights look like long bright lines. **Fix**: require persistence and a minimum length, and mask the reflection area once.
:::
::: q 4. Document corner finder
A phone photo of a page on a dark desk, slightly tilted, maybe curled, lit from one side. Output the four page corners.
---
| Stage | Why |
|---|---|
| Gray + Gaussian blur | paper texture must not create edges |
| Canny | white page on dark desk: a strong boundary under any light |
| HoughLines, take the four dominant lines | the boundary is four straight sides. Voting works even if a corner is hidden |
| Intersect pairs of lines (a 2×2 system) | the corners of a quadrilateral are intersections of its sides |
| Refine with Harris in a small window | finds the exact point where both eigenvalues are large |
| Check: convex and more than 30% of the image | a cheap test that rejects wrong pairs |

**Failure**: a curled edge or a shadow adds extra lines. **Fix**: choose lines by votes and angle (two parallel pairs, far apart), use Harris only to refine, ask for a new photo if fewer than 4 valid corners.
:::
::: q 5. Coin counter
A phone 40 cm above a dark tray, coins of three known sizes, some touching, shiny metal. Count them and add their value.
---
| Stage | Why |
|---|---|
| Gray + **median** 5×5 | shiny texture gives speckle. The median removes it without smearing the rim |
| HoughCircles, HOUGH_GRADIENT, param1 about 100 | rims are strong closed edges |
| Peaks: dp 1.2, param2 about 30, minDist about 0.9 of the smallest diameter, radius limits from the camera height | each rim pixel votes along its gradient, so partly hidden coins are still found |
| Group radii into 3 clusters | fixed height: pixel radius is proportional to real diameter ($x=fX/Z$) |
| Sum the values, draw the circles | gives count and total, and a human can check |

**Failure**: two touching coins (or a glare ring) make a double peak or a false centre. **Fix**: minDist about 0.9 of the smallest diameter merges duplicates but keeps touching coins apart. Add diffuse light.
:::
::: q 6. Checkerboard corner finder
A student holds a board with $8\times5$ inner corners in front of a fixed webcam. Find all 40 as precisely as possible in every frame.
---
| Stage | Why |
|---|---|
| Gray + Gaussian 5×5, $\sigma\approx1$ | corner detection differentiates, so suppress noise. Colour has no information here |
| Harris (blockSize 3, ksize 3, $k=0.04$) or Shi-Tomasi | at a junction both eigenvalues are large ($R>0$). Along a side only one is, so edges are rejected |
| $R>0.01R_{max}$ then NMS (min distance about a third of a square) | one corner gives a blob of high $R$. Keep its peak |
| Keep the 40 strongest and check the 8×5 grid | layout knowledge rejects background corners |
| Sub-pixel refinement (`cv2.cornerSubPix`) | calibration needs fractions of a pixel |

**Failure**: far away or strongly tilted, squares shrink to a few pixels and corners merge (Harris is not scale-invariant). **Fix**: need squares of at least 15 px, set blockSize to about a third of a square, reject frames that fail the grid check.
:::
::: q 7. Faded lecture-notes cleaner
A phone photo of handwriting under one desk lamp: one bright side, one dark side, faint ink, isolated specks. Output an even, high-contrast page for OCR.
---
| Stage | Why |
|---|---|
| Gray (or the V channel) | lighting lives in intensity |
| Median 3×3 | specks are impulse noise. The median keeps thin strokes sharp |
| Estimate the background: very wide Gaussian ($\sigma\approx25$, kernel 151) | ink is high frequency, lamp shading is low frequency |
| Flatten: $g=255\cdot f/\text{background}$ | removes the bright-to-dark gradient |
| Contrast stretch, clip at 1% and 99% | faint ink uses a narrow range. A linear stretch avoids the noise boost of equalization |
| Unsharp mask ($\sigma\approx1$, $\lambda\approx1$) | restores stroke crispness |

**Failure**: a large dark area (thick drawing or a thumb) is wider than the blur, so it is treated as shading and washed out. **Fix**: estimate the background with a window clearly larger than the thickest ink, better with a large median.
:::
::: q 8. Metro safety-line monitor
A fixed camera sees a bright yellow strip on the platform edge, day and night, with feet hiding parts. Find its two long edges.
---
| Stage | Why |
|---|---|
| Gaussian blur 5×5 | removes noise and LED flicker |
| BGR → HSV, keep H 20 to 35, S > 100, V > 80 | hue separates colour from brightness, so one range works day and night |
| ROI on the platform half, then Canny 50/150 on the yellow mask | the mask boundary is a clean strong edge |
| HoughLinesP (threshold about 80, minLineLength 150, maxLineGap 40) | long straight edges. Voting and a large gap bridge the feet |
| Keep the two longest near-parallel segments, median over N frames | a fixed pair of parallel lines. The median rejects one-frame outliers |

**Failure**: a yellow jacket or a train stripe enters the mask and wins the vote. **Fix**: accept only segments within 5° of the known platform direction and longer than 150 px.
:::

=== weeks | sheets | Weekly sheets 1 to 6 | All tutorial problems and discussion questions, solved | Tutorial sheets, weeks 1 to 6 (Fall 2026)
## Week 1: images
::: q Projection of (0.4, 0.2, 2.0) m with $f=0.05$ m, then at $Z=4$ m
---
$x=\dfrac{0.05(0.4)}2=\mathbf{0.01}$ m, $y=\mathbf{0.005}$ m. At 4 m: **0.005** and **0.0025** m. Twice the depth, half the size.
:::
::: q Storage of a 640 × 480 8-bit image. Gray value of RGB (220, 40, 40)
---
**256** levels, $307\,200$ bytes $=\mathbf{300}$ KB · $0.299(220)+0.587(40)+0.114(40)=\mathbf{93.8}\approx94$: much darker than the red channel suggests, because the eye gives red only 30%.
:::
::: qa
Q: Why is vision ill-posed and graphics well-posed?
A: Graphics goes forward: one 3D scene gives one image. Vision goes back: depth is lost, so many scenes give the same image and prior knowledge is needed.
Q: Why does OpenCV use BGR and what bug does it cause?
A: Early camera hardware and Windows bitmaps stored blue first. Matplotlib expects RGB, so red and blue are swapped: faces look blue. Fix with `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`.
Q: More pixels or more intensity levels for a medical image?
A: Defend one. Soft tissue such as X-ray or CT needs more levels, because the differences are faint. Tiny cracks or microcalcifications need more pixels.
:::
## Week 2: filters
::: q Box filter, then sharpening $[0,-1,0;-1,5,-1;0,-1,0]$, at the centre of 10…90
---
$450/9=\mathbf{50}$ (smoothing) · $5(50)-(20+40+60+80)=\mathbf{50}$: on a straight ramp both change nothing.
:::
::: q $5\times5$ Gaussian: multiplications per pixel. Point operator for double contrast, then 20 darker
---
Direct **25**, separable $5+5=\mathbf{10}$ · $\alpha=\mathbf2,\ \beta=\mathbf{-20}$
:::
::: qa
Q: Why does a median remove salt and pepper and a Gaussian smear it?
A: The outlier goes to the end of the sorted list and is never chosen. In a weighted average it always counts.
Q: Why does associativity of convolution matter?
A: Blur and derivative can be combined into one kernel, the derivative of Gaussian: one pass instead of two.
Q: Why reflect the border and not pad with zeros?
A: Zeros add a black frame and false edges. Reflection continues the image naturally.
:::
## Week 3: pyramids and Fourier
::: q Pyramid 256, 128, 64, 32: total pixels against the base
---
$\dfrac{65536+16384+4096+1024}{65536}=\mathbf{132.8\%}$, close to $\frac43$
:::
::: qa
Q: 512 × 512 image, every second pixel dropped without blur. What appears?
A: Aliasing: detail finer than 2 samples per cycle comes back as false coarse patterns (moiré, jagged edges).
Q: Formula of Laplacian level 0 and its meaning
A: $L_0=G_0-\text{expand}(G_1)$. It keeps the fine detail lost by blur and downsampling.
Q: Where is the energy in a centred spectrum of (a) sky (b) striped shirt?
A: (a) At the centre, low frequency. (b) Two bright dots away from the centre, across the stripe direction.
Q: Gaussian blur and sharpening in frequency
A: Blur is low-pass. Sharpening boosts the high frequencies.
Q: Why blur before downsampling and not after?
A: After sampling the false frequencies are already mixed with the real ones and cannot be removed.
Q: Why does a hybrid image change with distance?
A: From far, the eye loses the high frequencies, so you see the low-passed picture. From near, the fine detail wins.
:::
## Week 4: edges and Hough
::: q Sobel on rows 10, 10, 90
---
$G_x=0$, $G_y=\mathbf{320}$, magnitude 320, $\theta=\mathbf{90^\circ}$, horizontal edge. The same patch came in the midterm.
:::
::: q NMS on [5, 15, 55, 40, 10, 5], then thresholds 12 and 45
---
Only position **3** (55) is larger than both neighbours. $55\ge45$: **strong**.
:::
::: q $\rho$ at $\theta=0^\circ$ for (0,0), (2,0), (4,0)
---
$\rho=x=\mathbf{0,\ 2,\ 4}$: three **different** values, so they do not lie on one vertical line. At $\theta=\mathbf{90^\circ}$, $\rho=y=0$ for all three: they share the horizontal line $y=0$.
:::
::: watch The sheet speaks of "the shared value"
At $0^\circ$ nothing is shared. It is true at $90^\circ$. Say this in one line if the question comes back.
:::
::: qa
Q: Why blur before the gradient?
A: A derivative amplifies noise. After the gradient, the false edges are already there.
Q: Why is an ROI mask better than tuning Hough?
A: Wrong lines never get a vote. Tuning also removes good lines.
Q: Why $(\rho,\theta)$ and not $y=mx+b$?
A: The slope of a vertical line is infinite. $\rho$ and $\theta$ are bounded, so the accumulator is finite.
:::
## Week 5: Harris
::: q Classify (500, 480), (900, 1), (2, 1). Then $R$ for (300, 250) and (400, 0), $k=0.05$
---
**Corner, edge, flat** · $75000-0.05(550)^2=\mathbf{+59875}$: corner · $0-0.05(400)^2=\mathbf{-8000}$: edge
:::
::: q The same corner before and after a 3× zoom: $M=\text{diag}(10,8)$, then $\text{diag}(2,1)$
---
$R$ falls from $80-0.05(18)^2=\mathbf{63.8}$ to $2-0.05(3)^2=\mathbf{1.55}$. The window size did not change, so it now sees a small, almost straight part: a fixed threshold loses the corner.
:::
::: qa
Q: Why is Harris invariant to rotation and not to scale?
A: Rotation turns the eigenvectors but keeps the eigenvalues. Zoom changes what is inside the window, so the eigenvalues change.
Q: Why is det(M) = 0 on a pure edge?
A: All gradients point one way, so $M$ has rank 1 and one eigenvalue is zero.
Q: When do Harris and Shi-Tomasi rank corners differently?
A: When one eigenvalue is much larger than the other. Shi-Tomasi looks only at the smaller one. Harris is also changed by the size of the larger one.
:::
## Week 6: descriptors
::: q Ratio test: (0.28, 0.31) and (0.15, 0.52)
---
$0.28/0.31=\mathbf{0.90}$: **reject**, two almost equal candidates · $0.15/0.52=\mathbf{0.29}$: **accept**, one clear winner
:::
::: q Size of SIFT and ORB. Which one for 30 frames per second, if they take 40 ms and 4 ms?
---
SIFT: 128 floats × 4 bytes $=\mathbf{512}$ bytes. ORB: 256 bits $=\mathbf{32}$ bytes. One frame lasts $1000/30=33.3$ ms: 40 ms is too slow, 4 ms is fine: **ORB**.
:::
::: qa
Q: Why does SIFT find a dominant orientation first?
A: The patch is turned to this direction, so the descriptor stays the same when the image rotates.
Q: When does the ratio test reject a correct match?
A: Repeated patterns: windows, fences, bricks. Use the geometry (RANSAC), larger patches or cross-check.
Q: Why is Hamming faster than Euclidean distance?
A: XOR and bit count are one or two CPU instructions for 64 bits. Euclidean needs 128 subtractions, squares and sums.
:::

=== sheet78 | sheets | Sheets 7 and 8 | Homography, camera, CNNs: solved | Sheets 7 and 8 (Lectures 6 and 7), recalculated
**The most useful sheets for the final**: these topics came after the midterm.
## Sheet 7: homography, camera, light
::: q 1. Pixel pitch 5.6 µm, $f=4.2$ mm (4)
$f_x$? Which matrix changes with zoom, and with three steps to the left?
---
$f_x=4.2/0.0056=\mathbf{750}$ px · zoom: $\mathbf K$ · walking: $\mathbf{[R|t]}$
:::
::: q 2. Apply $H=\begin{bmatrix}1&2&1\\0&3&-2\\0.25&0&1\end{bmatrix}$ to (4, 3) (5)
---
1. $x'=4+6+1=11$, $y'=9-2=7$, $w'=1+1=2$
2. Point $\mathbf{(5.5,\ 3.5)}$
3. Not affine: the entry **0.25** in the bottom row. Without dividing you get (11, 7), twice too far.
:::
::: q 3. Degrees of freedom and when one homography is enough (5)
---
2, 3, 4, 6, 8 · A **planar scene**, or a camera that **only rotates**. (i) yes (ii) yes (iii) no: near and far parts move differently, **parallax ghosting**.
:::
::: q 4. RANSAC: 168 and 14 inliers of 240, threshold 2.0 (5)
---
1. **70%**: trust it. **5.8%**: do not use this $H$. Check `drawMatches`, get better matches (ratio test, more overlap, another detector).
2. 2.0 = the largest reprojection error in **pixels** for an inlier
3. $H$ has 8 unknowns and each match gives 2 equations. The final fit uses all inliers to average out small noise. Outliers do not agree with each other, so they never form a large group.
:::
::: q 5. Calibration: 0.42 px (16 views) and 1.4 px (6 blurry views) (5)
---
0.42: **excellent**. 1.4: **above 1, shoot again**, sharp, 15 or more views, different tilts · `cv2.undistort` needs $K$ and the distortion coefficients · A chessboard is flat, its size is known, and its corners are found to sub-pixel accuracy.
:::
::: q 6. Light and colour numbers (5)
(a) Codes 120 and 240: light ratio? (b) 20 megapixel RGGB: numbers in the photo, measured, interpolated? (c) White balance before or after gamma? (d) HDR steps?
---
(a) $2^{2.2}=\mathbf{4.59}$ · (b) **60 million**, **20** measured, **40** interpolated · (c) **Before**: it is a multiplication of light, true only in linear values · (d) Bracket, linearise, weighted merge, tone-map
:::
::: q 7. Name the stage, the mechanism, the fix (5)
(a) A panorama is aligned, but a bright-to-dark step runs through the sky. (b) At 2× zoom, distances are wrong by a factor of two.
---
(a) **Exposure or white balance** (and vignetting), not geometry: the phone changed exposure between shots. Lock exposure and white balance, gain compensation, feather or multi-band blending.
(b) **Intrinsics**: zoom doubled $f_x$, but the old $K$ is used. Calibrate at 2×, or scale $f_x,f_y$ for the new zoom.
:::
::: qa
Q: Why does K belong to the device and [R|t] to the shot?
A: K holds the lens and sensor. They stay the same until you zoom. The position and direction change with every photo.
Q: Noise is physics, not a defect. So what?
A: At night few photons arrive, so shot and read noise are large compared with the signal. Do not only tune thresholds: collect more light (exposure, aperture, lamp) or average frames.
:::
## Sheet 8: classification and CNNs
::: q 1. Softmax of [2.0, 1.0, 0.1], true class first (4)
---
$7.39+2.72+1.11=11.22$: $\mathbf{0.66,\ 0.24,\ 0.10}$ · $L=-\ln0.66=\mathbf{0.42}$ · if $P=0.05$: $L=\mathbf3$
:::
::: q 2. The best of 30 settings on the test set gives 88% (5)
---
**Leakage**: the test set chose the settings, so the real accuracy will be **lower** · $W$: train. $\eta$ and $k$: validation. Final number: test · kNN is slow at prediction and must store the whole training set.
:::
::: q 3. $48\times48\times3$, 8 classes (5)
Parameters of a linear classifier? Of a net with 100 hidden units? A ring around a class?
---
Input 6912. Linear: $6912(8)+8=\mathbf{55\,304}$ · Net: $6913(100)+101(8)=691\,300+808=\mathbf{692\,108}$ · A linear boundary is a straight line and cannot close a ring. The hidden ReLU layer bends the boundary.
:::
::: q 4. Gradient descent on $(w+1)^2$ from $w_0=5$ (8)
---
1. $\frac{dL}{dw}=2(w+1)$. $\eta=0.3$: $5-0.3(12)=\mathbf{1.4}$, then $1.4-0.3(4.8)=\mathbf{-0.04}$
2. $\eta=1.5$: $5-18=\mathbf{-13}$, then $-13+36=\mathbf{23}$: **diverges**
3. Error is multiplied by $(1-2\eta)$ each step: converges for $\mathbf{0<\eta<1}$
4. Curves: too small = almost flat, raise $\eta$. Good = smooth fall, keep. Too large = jumps or rises, divide by 10.
:::
::: q 5. P: train 96%, validation peak 64% at epoch 5. Q: 41% and 39%, flat (5)
---
P: **overfitting**: augmentation, dropout, weight decay. Keep the **epoch-5 checkpoint**. Q: **underfitting**: bigger model, train longer. First check $\eta$ and the training setup.
:::
::: q 6. Spam: TP 45, FN 15, FP 5, TN 935 (5)
---
Accuracy **98%**, precision $45/50=\mathbf{90\%}$, recall $45/60=\mathbf{75\%}$ · "Never spam": accuracy **94%**, recall **0** · A lost important e-mail is worse: watch **precision**.
:::
::: q 7. $56\times56\times3$, 24 kernels $7\times7$, stride 2, padding 3 (5)
---
$\lfloor55/2\rfloor+1=28$: $\mathbf{28\times28\times24}$ · $(147+1)24=\mathbf{3552}$ · stride 1, no padding: $\mathbf{50\times50\times24}$
:::
::: q 8. A whole network on $32\times32\times3$ (5)
12 kernels 5×5, pool, 24 kernels 3×3 with padding 1, pool, dense 10.
---
| Layer | Output | Parameters |
|---|---|---|
| conv 1 | 28×28×12 | $(75+1)12=912$ |
| pool | 14×14×12 | 0 |
| conv 2 | 14×14×24 | $(108+1)24=2616$ |
| pool | 7×7×24 | 0 |
| flatten | 1176 | 0 |
| dense | 10 | $1177(10)=11\,770$ |
| **total** | | **15 298**, most in the dense layer |
:::
::: q 9. Dense 400 against 20 kernels $5\times5$ on $48\times48\times3$ (5)
---
$6913(400)=\mathbf{2\,765\,200}$ against $(75+1)20=\mathbf{1520}$: **1819** times more · **Locality**: a kernel sees a small region. **Weight sharing**: the same weights everywhere. **Shift-equivariance**: a feature is found wherever it moves.
:::
::: q 10. Max-pool the rows [1 3 2 0], [4 2 1 5], [0 1 3 2], [2 6 1 1] (3.5)
---
$\begin{bmatrix}4&5\\6&3\end{bmatrix}$ · $20\times20\times32$ gives $\mathbf{10\times10\times32}$, **0** parameters · Less computation and small shift tolerance. Deeper: smaller size, more channels.
:::
::: q 11. 300 photos, 4 classes, backbone gives 1280 numbers (5)
---
$1281(4)=\mathbf{5124}$ trained parameters · Freeze and train only the head: 300 photos are too few · 20 000 similar photos: fine-tune with $\eta\le10^{-4}$. 500 000 radar pictures: train from scratch.
:::
::: q 12. Classical, learned or both? (3)
---
Width to 0.1 mm: **classical** (geometry and calibration) · 12 bird species, 40 000 photos: **learned** · 150 photos, CPU, 100 ms: **combination**: classical alignment and ROI, then a small frozen backbone with a new head.
:::
::: qa
Q: Why always report a dumb baseline?
A: It shows if the model learned anything. For 10 balanced classes, guessing gives 10%.
Q: Why does a CNN beat a two-layer net on CIFAR-10?
A: Flattening throws away which pixels are neighbours. Convolution keeps them with local kernels.
Q: Why do the first layers look like edge filters?
A: Edges and colour blobs are useful for every image. Later layers mix them into shapes of the training classes.
Q: Pooling as a pyramid?
A: Both shrink the image step by step. In a CNN the content of each level is learned.
:::

=== oldsheets | sheets | Older sheets: 1, 2 and 10 | Spring 2025 questions, answered | 01, 02 and 10_Sheet_CSE5635 (Spring 2025)
These sheets have no model answer on Moodle. The answers here are worked from the lectures.

## Sheet 1
::: qa
Q: Main purpose of computer vision?
A: To **understand visual information**: extract meaning from images.
Q: Which step removes noise to improve an image?
A: **Preprocessing.**
Q: What does OCR do?
A: Converts an image of text into real, editable text.
Q: Which method sorts images into categories by content?
A: The proper term is **image classification**. It is not among the sheet's four options. The nearest one listed is semantic segmentation, which classifies every pixel.
Q: Which method finds specific objects in still or moving frames?
A: **Object detection.**
Q: Read an image with OpenCV, with Matplotlib, and read a video.
A: `img = cv2.imread('a.jpg')`. `img = plt.imread('a.jpg')`. Video: `cap = cv2.VideoCapture('v.mp4')`, then loop `ok, frame = cap.read()` until `ok` is False, and `cap.release()`.
Q: OpenCV against Matplotlib when reading images?
A: OpenCV returns **BGR**, Matplotlib returns **RGB**. OpenCV returns `None` silently if the path is wrong. Matplotlib raises an error.
Q: Why call `cv2.waitKey()`?
A: It waits for a key and lets the window draw itself. `waitKey(0)` waits for ever, `waitKey(1)` waits 1 ms, which is what a video loop needs. Without it `imshow` shows nothing.
:::
## Sheet 2
::: qa
Q: Vision reconstructs and understands a 3D scene from its...?
A: **2D images.**
Q: A 2D array of numbers in image processing is a...?
A: **Matrix.** Each entry is a pixel holding intensity (three values for colour).
Q: Gray lies between which colours?
A: **White and black.**
Q: What types of image transformation are there?
A: **Point processing / filtering** changes the pixel *values* (range). **Warping** changes the pixel *positions* (domain).
Q: Name the point operations that darken, lighten, invert, raise and lower contrast, with an equation for each.
A: Darken $x-128$. Lighten $x+128$. Invert $255-x$. Lower contrast $x/2$. Raise contrast $2x$. A non-linear version: $255\,(x/255)^{\gamma}$, with $\gamma>1$ darker and $\gamma<1$ brighter.
Q: Rank of the $3\times3$ box kernel written as a column times a row?
A: **Rank 1.** Separable means rank 1: one column times one row.
Q: Cost of filtering an $M\times M$ image with an $N\times N$ kernel?
A: Not separable: $M^2N^2$. Separable: $2NM^2$.
Q: Separate the kernel $\frac1{16}[1\,2\,1;\,2\,4\,2;\,1\,2\,1]$.
A: $\frac14\begin{bmatrix}1\\2\\1\end{bmatrix}\cdot\frac14\begin{bmatrix}1&2&1\end{bmatrix}$
Q: Two blurred photos: one smooth, one with blocky square marks. Which filter made each?
A: Smooth and natural: **Gaussian**. Visible square artefacts: **box**.
Q: Horizontal against vertical Sobel?
A: $S_x$ measures change left to right, so it shows **vertical** edges. $S_y$ measures change top to bottom, so it shows **horizontal** edges. In the tower photo the image with the vertical columns bright used $S_x$, the one with the floors bright used $S_y$.
:::
::: q Sheet 2, Q7: box filter on a 10 × 10 image
Rows 3 to 6 hold a bright block (60s and 90s) with a hole of 0 inside, plus a few isolated pixels of 50 and 90. Run the $3\times3$ box filter. What do you get?
---
1. Slide the window, add the nine values, divide by 9.
2. First window (top-left): seven zeros and two 50s in row 3, so $100/9\approx11.1$
3. Next window to the right: $(50+50+60)/9\approx17.8$
4. Around the hole: eight 60s and one 0 give $480/9\approx53.3$, so the hole is filled in and the block edges become ramps.
5. The pattern: isolated pixels spread out and fade, edges blur. Try the **Filter lab** in Practice to see it.
:::
## Sheet 10: homographies
::: qa
Q: Why can a homography relate two views of a plane?
A: Points on a plane have only 2 coordinates, so each camera view of it is an invertible $3\times3$ map. View 1 to plane to view 2 is a product of two such maps: one $3\times3$ matrix.
Q: Minimum number of correspondences, and why?
A: **4.** $H$ has 8 degrees of freedom and each pair gives 2 equations.
Q: One case where it is valid and one where it fails?
A: Valid: two photos of a poster, or a camera rotating on a tripod. Fails: walking sideways in a street with near and far objects (parallax).
Q: Fundamental matrix against homography?
A: $H$ maps a **point to a point** and needs a plane or pure rotation. $F$ maps a **point to a line** (the epipolar line), works for general 3D scenes and motion, has 7 DoF and rank 2.
Q: How does camera rotation affect the homography?
A: Pure rotation gives $H=K R K^{-1}$ for the **whole** scene, whatever the depth.
Q: The plane has texture but no clear corners. Problem?
A: Few repeatable keypoints, so few and badly localised matches. $H$ becomes unstable. Use blob features (SIFT), direct alignment, or add markers.
Q: Why is $H$ defined only up to scale?
A: Homogeneous points $(x,y,w)$ and $(kx,ky,kw)$ are the same point, so $H$ and $kH$ give the same result. We usually fix the last entry to 1.
Q: A point gets $w=0$ after the transform. Meaning?
A: It goes to **infinity**: a direction, such as a vanishing point.
Q: Can $\det H=0$?
A: A valid homography must be invertible, so no. A zero determinant squashes the plane to a line or a point.
Q: What can a homography model?
A: Translation, rotation, scale, shear, affine and perspective.
Q: Describe $H=\begin{bmatrix}1&0.2&100\\0.1&1&50\\0.0005&0.0002&1\end{bmatrix}$.
A: Shift by about (100, 50), slight shear and rotation (0.2 and 0.1), and a mild **perspective** tilt from the last row: points further right and down get a larger $w$, so they shrink.
Q: How does noise in the matches affect $H$, and how do more than 4 points help?
A: With exactly 4 points $H$ fits the noise too. More points give an overdetermined least-squares problem that averages noise out. RANSAC removes outliers first.
Q: Why normalise the coordinates in DLT?
A: Pixel values (hundreds), their products (tens of thousands) and ones sit in one matrix, so it is badly conditioned. Shift to zero mean and scale to average distance $\sqrt2$, solve, then undo.
Q: Can SVD give a bad homography?
A: Yes: with collinear or repeated points, or outliers, the solution is degenerate or meaningless even though SVD returns something.
Q: All points lie on one line. Result?
A: The equations are dependent, so $H$ is not determined. No three of the four minimal points may be collinear.
Q: Uses of homographies?
A: Panorama stitching. Flattening a tilted document or a whiteboard. Placing a virtual poster on a wall in AR. Camera calibration from a chessboard. Aligning drone photos of flat ground. Checking whether a region was pasted from another view.
:::

=== past | exam | This semester's midterm and quizzes, solved | The best guide to how the final is written | Midterm Fall 2026, Quiz 1, Quiz 2 and Quiz 1 compensation
::: rule Shape of the midterm (20 marks, 90 minutes)
**Q1** ten multiple-choice, 5 marks. **Q2** five calculations, 10 marks: convolution, Sobel, Canny trace, Hough voting, Harris. **Q3** one pipeline design, 5 marks: stages 1, justification 2, failure and fix 2.
The class average was 92% on Q1, 76% on Q2 and only 62% on the design question. **The design question is where marks are lost.**
:::

## Midterm, question 1
::: mcq
Q: Which fact makes an image ambiguous to interpret?
- Every 2D image fixes one 3D scene
- Sensors record geometry instead of light
* Different mixes of geometry, light and material can give similar images
- Images show hidden surfaces completely
> That is the ill-posed inverse problem.
Q: What does separability buy for a $K\times K$ kernel?
* about $2K$ operations per pixel instead of $K^2$
- no border problem
- every filter becomes Gaussian
- a zero frequency response
> A row pass and a column pass.
Q: Risk of full histogram equalization on a noisy image?
* it can amplify noise and look flat and muddy
- it removes all dynamic range
- it blocks later geometric steps
- it makes the lighting uniform
> It stretches the noise with the signal.
Q: `cv2.filter2D` with a Sobel-x kernel computes...
- a true convolution, because it always flips
* correlation: no flip, and for Sobel this is a harmless simplification
- the gradient with a wrong direction
- nothing, it needs float images
> `filter2D` never flips the kernel. Flipping Sobel only changes the sign.
Q: Sampling condition to avoid aliasing for maximum frequency $f_{max}$?
- $f_s\le f_{max}/2$
- $f_s=f_{max}$
* $f_s\ge2f_{max}$
- $f_s\ge f_{max}/2$
> At least two samples per cycle.
Q: What happens at each level of a Gaussian pyramid?
- sharpen and upsample
- keep only edge pixels
* smooth, then downsample, usually by two
- merge the colour channels
> Blur first, then drop pixels.
Q: Why $\rho=x\cos\theta+y\sin\theta$ and not $y=mx+b$?
- it is faster
* vertical lines keep finite, bounded parameters
- it needs no edge detection
- it works on colour images only
> With $y=mx+b$ the slope becomes infinite.
Q: `Canny(gray, 200, 250)` then `HoughLinesP(threshold=30, ...)` returns almost no lanes. Check first...
- the Hough threshold, it is too low
* the Canny thresholds: too high, so the edge map is nearly empty
- minLineLength, it is too small
- maxLineGap, it is too large
> No edges, no votes.
:::

## Midterm, question 2: the calculations
::: q Q2.1 Convolution
$I=\begin{bmatrix}10&20&30\\40&50&60\\70&80&90\end{bmatrix}$. (a) Sharpen with $\begin{bmatrix}0&-1&0\\-1&5&-1\\0&-1&0\end{bmatrix}$ at the centre. (b) Box filter with zero padding at the top-left pixel.
---
1. (a) $5(50)-(20+40+60+80)=250-200=\mathbf{50}$
2. (b) Only 10, 20, 40, 50 are inside: $120/9\approx\mathbf{13.3}$
:::
::: q Q2.2 Sobel
$P=\begin{bmatrix}10&10&10\\10&10&10\\90&90&90\end{bmatrix}$. Find $G_x,G_y$, magnitude, orientation in degrees and in words.
---
1. $G_x=0$: left and right columns are identical
2. $G_y=(90+180+90)-(10+20+10)=360-40=\mathbf{320}$
3. $|G|=320$, $\theta=\text{atan2}(320,0)=+90^\circ$
4. The gradient points **down**, toward the bright row. The edge is **horizontal**.
:::
::: q Q2.3 Canny on a strip
All gradients are horizontal, so NMS compares left and right neighbours. End pixels do not count. $T_{low}=15$, $T_{high}=50$. Magnitudes p1 to p8: 5, 20, 60, 45, 8, 30, 25, 3.
---
1. NMS: p3 ($60>20,45$) and p6 ($30>8,25$) survive. The others lose to a larger neighbour.
2. p3 $=60\ge50$: **strong**. p6 $=30$ in $[15,50)$: **weak**.
3. p6 is not next to p3 (p4 and p5 were suppressed), so it finds no strong anchor and is dropped.
4. Final edge: **p3 only**
:::
::: q Q2.4 Hough voting
Edge pixels $(1,3),(3,1),(2,2)$. $\rho$ at $90^\circ$ and at $45^\circ$. Which cell gets three votes and which line is it?
---
1. $90^\circ$: $\rho=y=3,1,2$: three cells
2. $45^\circ$: $\rho=0.707(x+y)=0.707(4)=2.83$ for all three
3. Peak at $(45^\circ,\,2.83)$: the line $\mathbf{x+y=4}$
:::
::: q Q2.5 Corners
(a) Classify (950, 820), (1100, 4), (3, 2), (6, 700). (b) $\lambda=100,80$, $k=0.04$: find $R$.
---
1. (a) Corner, edge, flat, edge
2. (b) $\det=8000$, trace $=180$: $R=8000-0.04(32400)=8000-1296=\mathbf{+6704}$: corner
:::

## Midterm, question 3: smart parking
::: q Design a pipeline that finds empty parking bays
One fixed overhead camera, outdoor car park, classical tools only. (a) Stages. (b) One-sentence reason each. (c) One realistic failure and a concrete fix.
---
| Stage | Why |
|---|---|
| 1. Gray + Gaussian blur 5×5 | derivatives amplify noise. Colour thresholds are fragile in changing daylight |
| 2. Canny 50/150 on the whole frame | car outlines and painted lines are strong gradients. Hysteresis keeps long contours |
| 3. Bay ROI polygons on the edge map, drawn once | fixed camera: one decision per bay. Masking **after** Canny avoids false edges along the mask border |
| 4. Edge density per bay = edge pixels ÷ bay area | empty asphalt is almost flat, a car adds many edges |
| 5. Relative threshold: occupied if density > 2 × that bay's empty baseline | survives different asphalt, worn paint and light |
| 6. Majority vote over 5 frames | a passing person or one noisy frame cannot flip the bay |

**Failure**: a hard shadow of a tree or a car adds strong edges, so an empty bay is reported occupied.
**Fix**: compare with that bay's own baseline for the time of day, and add a corner-count test: a car gives many short edges and corners in several directions, a shadow gives a few long ones.
:::
| Other failures that earn full marks | Accepted fix |
|---|---|
| sun or glare washes out a silver car, so it looks empty | lower Canny thresholds in that bay, add a second cue (mean intensity or corner count), shorter exposure |
| wind shakes the camera, so ROIs no longer line up | re-align every frame from fixed landmarks (Harris corners of line intersections), mask a margin, stiffen the mount |
| a person or trolley stands in the bay | need edges over about half of the bay with car size, vote over frames |
| a car parked across two bays | give it to the bay with the larger covered share, flag low confidence |
| night, headlights | exposure control or infrared light, separate night thresholds |
| rain or dirt on the lens | detect it globally (edges drop in all bays at once) and raise a maintenance alert |

::: tip Write a failure in four parts
**Symptom → stage → cause → fix.** Example: bay 4 is empty but reads occupied → Canny keeps the shadow border → a shadow changes brightness, not the object → baseline by time of day plus a corner test.
:::

## Quizzes
::: q Quiz 1 (weeks 1 to 3): short answers
(a) Box-filter the centre of $\begin{bmatrix}10&20&30\\40&50&60\\70&80&90\end{bmatrix}$. (b) Give the projection equation for $y$ and name the lost variable. (c) Stripes repeat every 6 px, you keep every 4th pixel without blur. Aliasing?
---
1. (a) $450/9=\mathbf{50}$
2. (b) $y=fY/Z$. The depth $Z$ is lost.
3. (c) $6/4=1.5$ samples per period, below 2: **yes**.
:::
::: q Quiz 2 (lectures 5 to 7): the calculations
(a) 1000 patients, 50 flagged, 15 of them ill, 20 ill in total: precision, recall? (b) 20 cm object at 100 cm appears 400 px: $f_x$? (c) $48\times48\times3$, 8 kernels $5\times5$, stride 1, no padding: output and parameters? (d) Codes 100 and 150, $\gamma\approx2.2$: light ratio? (e) Train 97%, validation 78% at epoch 5 then 70% at 25?
---
1. (a) $15/50=0.30$ and $15/20=0.75$
2. (b) $400(100)/20=2000$ px
3. (c) $44\times44\times8$, $(75+1)8=608$
4. (d) $1.5^{2.2}\approx2.4$ times
5. (e) Overfitting: early stopping or augmentation
:::
The conceptual questions of Quiz 2 were: weight sharing in conv layers, ORB with the wrong norm, accuracy against recall on rare classes, 4 points for a homography, and DoG extrema over scale. All of them are in the quiz questions at the end of Lectures 5, 6 and 7.

=== spring25 | exam | Spring 2025 midterm and quizzes, solved | The same course one year earlier | Midterm Spring 2025 (20 marks), Quiz 1 and Quiz 2, Spring 2025
## Midterm, question 1 (10)
::: q A(i). Line in Hough space, and why not slope-intercept (2)
---
$\rho=x\cos\theta+y\sin\theta$. $\rho$ = distance from the origin, $\theta$ = angle of the normal. A vertical line has infinite slope, but $\rho$ and $\theta$ are always finite.
:::
::: q A(ii). How does the accumulator work? (2)
---
1. Edge map (Canny)
2. For each edge pixel and each $\theta$: compute $\rho$, add 1 to cell $(\rho,\theta)$
3. Keep cells above a threshold (peaks)
4. Turn each peak back into a line
:::
::: q A(iii). Circles (2)
---
$(x-a)^2+(y-b)^2=r^2$: three unknowns, so a **3D** accumulator $(a,b,r)$. Each edge pixel votes for all possible centres at each radius. Peaks are circles, then remove duplicates. It costs much more memory and time.
:::
::: q B. Is $\frac1{16}[1\,2\,1;\,2\,4\,2;\,1\,2\,1]$ separable? (2)
---
**Yes**: it is the outer product of $\frac14[1\,2\,1]^T$ and $\frac14[1\,2\,1]$ (rank 1).
:::
::: q C. Nyquist and the Gaussian pyramid (2)
---
Sampling needs $f_s\ge2f_{max}$. Dropping pixels halves $f_s$. The Gaussian blur is low-pass: it lowers $f_{max}$ first, so there is no aliasing.
:::
## Midterm, question 2 (10)
::: q A. Write a Harris detector in OpenCV (8, two for each step)
Read as gray float32, compute the response, find the key points, draw them.
---
```python
import cv2, numpy as np
img = cv2.imread("corner.png", cv2.IMREAD_GRAYSCALE)
g = np.float32(img)
R = cv2.cornerHarris(g, blockSize=2, ksize=3, k=0.04)
R = cv2.dilate(R, None)              # only to see them better
ys, xs = np.where(R > 0.01 * R.max())
out = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
for y, x in zip(ys, xs):
    cv2.circle(out, (int(x), int(y)), 3, (0, 0, 255), -1)
```
`np.where` gives **row, column**, but `circle` wants **(x, y)**. That swap is the usual mistake.
:::
::: q B. Filtering and warping (2)
---
**Filtering changes the range** (the values): $G(x)=h\{F(x)\}$. **Warping changes the domain** (the positions): $G(x)=F(h\{x\})$.
:::
## Quiz 1 (15)
::: q 1. What kinds of image transformation are there?
---
**Filtering** (range) and **warping** (domain), as in the midterm.
:::
::: q 2. What is wrong with naive downsampling (delete even rows and columns)?
---
**Aliasing**: false patterns and jagged lines. Blur with a Gaussian first, then drop.
:::
::: q 3. A zebra: thin stripes (1), wide stripes (2), smooth nose (3). What survives higher in the pyramid? Can you rebuild the original?
---
Thin stripes vanish first, wide stripes blur but stay longer, the smooth area hardly changes. You **cannot** rebuild it from the top level alone, because blur removed the detail. Keep the **Laplacian pyramid** (the residuals): $G_i=L_i+\text{expand}(G_{i+1})$ gives it back exactly.
:::
## Quiz 2 (15)
::: q 1. Which error surface shows a good feature? (3)
Three surfaces of $E(u,v)$: almost flat, a valley, a bowl.
---
Flat = flat patch. Valley = **edge** (no change along the valley). The steep **bowl** = **corner**: the error grows in every direction, so this is the good feature.
:::
::: q 2. The regions of the $\lambda_1,\lambda_2$ plane (6)
---
!fig harris | Both near 0: flat. One much larger: edge. Top right, both large and similar: corner.
:::
::: q 3. What is lost when you count colours in a histogram? How do you solve it? (6)
---
The histogram forgets **where** the colours are. Two different pictures (an eye and a cat) can have the same histogram. **Solution**: divide the patch into cells, one histogram for each, and join them. SIFT does this with $4\times4$ cells.
:::

=== oldai | exam | Older AI quizzes: decision trees and rule chaining | Not computer vision. Read only if your lecturer asks | Quiz 1 and Quiz 2, Summer 2021 and Summer 2022
::: watch A different course content
These quizzes are from when CSE5635 was a general AI course. **None of it is in this semester's lectures.** They are here because they are in the past exams folder.
:::
::: rule ID3 decision tree
$$E=-\sum p_i\log_2p_i\qquad\text{Gain}=E(\text{parent})-\sum\frac{n_i}nE(\text{child}_i)$$
Choose the attribute with the largest gain, split, repeat until every box is pure.
:::
::: q Quiz 2, 2021. Aliens from Mars (5) or Venus (5)
Colour: green 4M 1V, red 1M 4V. Legs: two 1M 2V, three 4M 3V. Stench: yes 2M 1V, no 3M 4V. Height: short 2M 2V, tall 3M 3V.
---
1. $E=\mathbf1$ (half and half)
2. Gains: colour $1-0.722=\mathbf{0.278}$, legs 0.035, stench 0.035, height 0. Root = **colour**
3. Green: legs 2 → V, legs 3 → M. Red: stench yes → M, no → V

(The model answer draws 5 V under red and 3 M under three legs. The table gives 4 V and 4 M. The tree is the same.)
:::
::: q Quiz 2, 2022. Oak or pine
Hard: 3 oak 1 pine. Soft: 1 oak 3 pine. Density and grain split half and half.
---
1. Gains: **hardness** $1-0.811=0.189$, density 0, grain 0. Root = hardness
2. Hard: heavy → oak, light → pine. Soft: heavy → pine, light → oak
3. New: light + hard = **pine**, light + soft = **oak**
:::
::: q Quiz 1, 2021 and 2022. Backward and forward chaining
Rules: P0: X not reflective → pigeons. P1: many straight lines → functional **and** twisted forms. P3: functional → inspiring (and delete functional). P4: twisted → inspiring. P5: inspiring and pigeons → masterpiece. Data: S has straight lines, S is not reflective, K is shiny, K has straight lines.
---
1. **Backward** from "S is a masterpiece": masterpiece → inspiring → functional → straight lines ✓ → pigeons → not reflective ✓. Six lookups, proved.
2. **Forward**, step 1: P0 and P1 match (P1 twice). P0 fires: adds "S cooks pigeons".
3. Step 2: P0 and P1 match. P0 adds nothing new, so P1 fires: adds "S functional" and "S twisted forms".
4. Is "masterpiece" ever added? **No**: P1 adds "functional", P3 deletes it, forever. P5 is never reached.
:::
::: qa
Q: A and B are independent exactly when P(A∧B) = P(A)P(B)
A: **True**
Q: ID3 finds the optimal tree
A: **False**. It is greedy.
Q: Decision trees can only make binary classifiers
A: **False**
Q: Every decision tree can be written as rules
A: **True**. One rule for each path.
Q: Valid sentences are true in all models
A: The 2021 key says false, but by the definition of "valid" it is **true**.
:::

=== ideas | exam | Question ideas: keywords and steps | See the word in the question, know the method | All lectures, sheets and exams
Find the words you see in the question, then follow the steps.

| The question says | Use | Go to |
|---|---|---|
| pinhole, focal length, how big in the image | $x=fX/Z$ | [Lecture 1](#lec1) |
| patch and kernel, centre pixel, zero padding | multiply and add | [Lecture 2](#lec2) |
| salt-and-pepper, outlier | median: sort, take the middle | [Lecture 2](#lec2) |
| how many multiplications | $K^2$ against $2K$ | [Lecture 2](#lec2) |
| histogram, CDF, equalize | round$((L-1)\cdot$CDF$)$ | [Lecture 2](#lec2) |
| cycles, stripes, samples, moiré | $f_s\ge2f_{max}$ | [Lecture 3](#lec3) |
| pyramid levels, total pixels | halve sides, 4/3 rule | [Lecture 3](#lec3) |
| gradient, orientation, Sobel | right − left, bottom − top, atan2 | [Lecture 4](#lec4) |
| strong, weak, $T_{low}$, $T_{high}$ | NMS, classify, chain | [Lecture 4](#lec4) |
| votes, accumulator, $\rho$, $\theta$ | $\rho=x\cos\theta+y\sin\theta$ | [Lecture 4](#lec4) |
| eigenvalues, structure matrix, $R$ | $\det-k\,\text{trace}^2$ | [Lecture 4](#lec4) |
| nearest and second-nearest distance | ratio test 0.75 | [Lecture 5](#lec5) |
| binary strings | XOR, count ones | [Lecture 5](#lec5) |
| $3\times3$ matrix and a point | multiply, then divide by $w$ | [Lecture 6](#lec6) |
| object width, distance, pixels | $f_x=wZ/W$ | [Lecture 6](#lec6) |
| field of view | $2\arctan(W/2f_x)$ | [Lecture 6](#lec6) |
| sRGB codes, light, blend | power 2.2, average, power 1/2.2 | [Lecture 6](#lec6) |
| symptom in a photo, which stage | stage, mechanism, fix | [Lecture 6](#lec6) |
| TP, FP, defects, patients | precision and recall | [Lecture 7](#lec7) |
| kernels, stride, padding | $\lfloor(N-F+2P)/S\rfloor+1$ | [Lecture 7](#lec7) |
| learnable parameters | $(F^2C+1)K$, $(n+1)m$ | [Lecture 7](#lec7) |
| train and validation curves | over, under, diverged | [Lecture 7](#lec7) |
| design a pipeline | stages, reasons, failure + fix | [Design questions](#sheet1c) |

::: rule Steps you can write from memory
**Filter value**: line up kernel and patch → multiply matching cells → add → divide by the factor → clip to 0 to 255 if `uint8`.
**Sobel**: $G_x$ = right − left (1, 2, 1) → $G_y$ = bottom − top → $\sqrt{G_x^2+G_y^2}$ → atan2 → say where it points and that the edge is perpendicular.
**Canny**: NMS → strong, weak, discarded → keep weak only if chained to strong → list the final pixels.
**Hough**: compute $\rho$ for each pixel at each $\theta$ → equal values are votes → peak → write the line.
**Harris**: det → trace → $R$ → sign → label.
**Homography point**: append 1 → multiply → divide by $w'$.
**CNN layer**: output size → depth = number of kernels → parameters with the $+1$.
**Confusion matrix**: write TP, FP, FN, TN first → then the ratios.
:::

=== suggest | exam | Suggested questions for the final | Practice questions in the same style, with answers | Built from the exam pattern above. Not from the lecturer
These are **practice questions I wrote** in the style of the midterm and quizzes, with weight on Lectures 5 to 7, which came after the midterm. Nobody can know the real exam.

::: q S1. Descriptor matching
Three queries have (nearest, second) distances A (0.18, 0.60), B (0.40, 0.44), C (0.27, 0.45). Threshold 0.75. Which matches survive? Two ORB pieces are 11001010 and 10011011. Find their distance and name the norm.
---
1. A: 0.30, accept. B: 0.91, reject. C: 0.60, accept.
2. XOR $=01010001$: three ones, distance 3. `cv2.NORM_HAMMING`.
:::
::: q S2. Homography
$H=\begin{bmatrix}1&0&10\\0&1&5\\0.01&0&1\end{bmatrix}$. Map $(100,50)$. Affine or projective? How many point pairs do you need to estimate such an $H$, and why?
---
1. $x'=110,\ y'=55,\ w'=0.01(100)+1=2$
2. Point: $(55,\,27.5)$
3. Projective, because the last row is not $[0\;0\;1]$.
4. 4 pairs: 8 unknowns, 2 equations each.
:::
::: q S3. Camera
A phone photo is 3000 px wide. A 30 cm ruler at 1.2 m appears 500 px wide. Find $f_x$, and the horizontal field of view. You then zoom 2×. What changes in $P=K[R|t]$?
---
1. $f_x=500(120)/30=2000$ px
2. $\text{FOV}=2\arctan(3000/4000)=2(36.87^\circ)=73.7^\circ$
3. $f_x,f_y$ double to 4000. $[R|t]$ stays.
:::
::: q S4. Blend in linear light
Average codes 50 and 200 with $\gamma=2.2$, by codes and by light.
---
1. By codes: 125
2. Light: $(50/255)^{2.2}=0.0278$, $(200/255)^{2.2}=0.586$, mean $0.307$
3. $0.307^{1/2.2}=0.585$, times 255 $\approx149$. This one is right.
:::
::: q S5. CNN arithmetic
Input $28\times28\times1$. Conv $5\times5$, 6 kernels, padding 2, stride 1. Max-pool 2×2. Conv $5\times5$, 16 kernels, no padding. Max-pool 2×2. Flatten. Dense 10. Give all sizes and parameters.
---
1. Conv 1: $28\times28\times6$, $(25+1)6=156$
2. Pool: $14\times14\times6$
3. Conv 2: $14-5+1=10$: $10\times10\times16$, $(25\cdot6+1)16=2416$
4. Pool: $5\times5\times16$, flatten 400
5. Dense: $(400+1)10=4010$. Total **6582**
:::
::: q S6. Metrics and threshold
5000 bank transactions, 50 fraud. The model flags 80 and 40 of them are fraud. Accuracy, precision, recall? The bank says missing fraud is worse than a false alarm. What do you change?
---
1. $TP=40,\ FP=40,\ FN=10,\ TN=4910$
2. Accuracy $4950/5000=99\%$, precision $0.50$, recall $0.80$
3. Lower the decision threshold: recall goes up, precision goes down.
:::
::: q S7. Panorama trouble
A student's panorama looks stretched like an explosion. `findHomography` reports 8 inliers of 150. A second pair aligns the buildings but the lamp posts are doubled. Explain both and fix them.
---
1. First: RANSAC found no real consensus (5%), so $H$ is meaningless. Take photos with more overlap and texture, tighten the ratio test, and refuse to warp below a minimum inlier count.
2. Second: the camera **translated**, so near posts have parallax. Rotate about one point, or keep the subject far or planar.
:::
::: q S8. Design with learning allowed
A farm app must tell healthy leaves from 3 diseases on a phone. 600 labelled photos, 8% of them the rare disease. Give stages, training strategy, evaluation and one failure with a fix.
---
1. Capture guide: leaf fills the frame, even light. Resize and normalise.
2. Baseline: a linear classifier or kNN.
3. Pretrained MobileNet, freeze, new 4-class head with $\eta\approx10^{-3}$, fine-tune the top blocks later with $\eta\le10^{-4}$.
4. Augmentation (flips, rotation, brightness) and class weights for the 8%.
5. Stratified split **by plant**, tune on validation, test once. Report recall per class and the confusion matrix, not only accuracy.
6. Failure: pink grow-lights shift the colours and the app reports disease. Fix: white balance with a gray card in linear space, and train with varied lighting.
:::

=== rules | rules | Revision sheet | Rules, steps, drawings and traps | All seven lectures
## Rules
::: rule Image formation
$$x=\frac{fX}{Z}\quad y=\frac{fY}{Z}\qquad\frac1{z_i}+\frac1{z_o}=\frac1f\qquad\text{FoV}=2\arctan\frac{d}{2f}$$
$$Y=0.299R+0.587G+0.114B$$
:::
::: rule Filtering
$$g=af+b\qquad s=\text{round}((L-1)\,\text{CDF})\qquad f_{sharp}=f+\alpha(f-f*G)$$
$$G_\sigma=\frac{1}{2\pi\sigma^2}e^{-(x^2+y^2)/2\sigma^2}\qquad K\approx6\sigma+1\qquad\sigma=\sqrt{\sigma_1^2+\sigma_2^2}\qquad K^2\to2K$$
:::
::: rule Scale and frequency
$$f_s\ge2f_{max}\qquad\text{pyramid storage}=\tfrac43\qquad L_i=G_i-\text{up}(G_{i+1})\qquad f*h\Leftrightarrow F\cdot H$$
:::
::: rule Edges, lines, corners
$$|G|=\sqrt{G_x^2+G_y^2}\qquad\theta=\text{atan2}(G_y,G_x)\qquad\rho=x\cos\theta+y\sin\theta$$
$$M=\sum w\begin{bmatrix}I_x^2&I_xI_y\\I_xI_y&I_y^2\end{bmatrix}\qquad R=\det M-k\,\text{trace}^2M\qquad\lambda=\tfrac{a+d}2\pm\sqrt{(\tfrac{a-d}2)^2+b^2}$$
:::
::: rule Matching
$$\frac{d_1}{d_2}<0.75\qquad\text{SIFT: }4\cdot4\cdot8=128\qquad\text{ORB: 256 bits, Hamming}\qquad\text{TPR}=\frac{TP}{P}\quad\text{FPR}=\frac{FP}{N}$$
:::
::: rule Geometry and camera
$$(x,y,w)\to(x/w,\,y/w)\qquad\text{DoF: }2,3,4,6,8\qquad H:\ 4\text{ pairs}$$
$$P=K[R|t]\qquad f_x=\frac{f_{mm}}{\text{pixel size}}=\frac{wZ}{W}\qquad\text{FOV}=2\arctan\frac{W_{img}}{2f_x}$$
:::
::: rule Light
$$\text{SNR}=\frac{S}{\sqrt{S+\sigma^2}}\qquad\text{light}=\left(\tfrac{code}{255}\right)^{2.2}$$
:::
::: rule Learning
$$s=Wx+b\qquad P_i=\frac{e^{s_i}}{\sum e^{s_j}}\qquad L=-\ln P_{true}\qquad W\leftarrow W-\eta\nabla L$$
$$\text{out}=\left\lfloor\tfrac{N-F+2P}{S}\right\rfloor+1\qquad(F^2C_{in}+1)K\qquad(n_{in}+1)n_{out}$$
$$\text{precision}=\frac{TP}{TP+FP}\qquad\text{recall}=\frac{TP}{TP+FN}$$
:::
::: rule Numbers worth remembering
Canny $T_{high}=2$ to $3\times T_{low}$ · Harris $k=0.04$ to $0.06$ · ratio test 0.75 · RANSAC $\tau=1$ to 3 px · calibration 10 to 20 views, RMS under 1 px · SIFT 128 floats, 512 bytes · ORB 256 bits, 32 bytes · split 60/20/20 · CIFAR-10 image 3072 numbers
:::

## Steps for each question
::: idea One output pixel of a filter
Line up kernel and patch → multiply cell by cell → add → divide by the factor → clip to 0 to 255. **Median**: sort 9 values, take the 5th.
:::
::: idea Sobel at one pixel
$G_x$ = right − left (1, 2, 1) → $G_y$ = bottom − top → $\sqrt{G_x^2+G_y^2}$ → atan2 → the edge is **perpendicular** to the gradient.
:::
::: idea Canny on numbers
Non-maximum suppression → above $T_{high}$: strong → between: weak → keep weak only if it is chained to a strong one → list the final pixels.
:::
::: idea Hough and Harris
**Hough**: $\rho=x\cos\theta+y\sin\theta$ for each pixel and angle → equal ρ is a vote → peak → line.
**Harris**: det, trace → $R$ → large positive corner, negative edge, near 0 flat.
:::
::: idea Matching
**SIFT**: $d_1/d_2<0.75$ accept. **ORB**: XOR, count the ones, smallest Hamming wins.
:::
::: idea Homography and camera
Point: append 1 → multiply → **divide by $w$**. Valid for a flat scene or a camera that only rotates. $f_x=\frac{wZ}W$, FOV $=2\arctan\frac W{2f_x}$.
:::
::: idea CNN shapes and parameters
Out $=\lfloor\frac{N-F+2P}S\rfloor+1$ → depth = number of kernels → conv $(F^2C_{in}+1)K$ → dense $(n_{in}+1)n_{out}$ → pooling 0 → add.
:::
::: idea Evaluation
TP, FP, FN, TN first → precision, recall → say which one matters: missed disease or defect → **recall**, false alarms → **precision**. Rare class: accuracy misleads.
:::
::: idea Design a pipeline
Stages in order → one reason for each → one failure for each → its fix. Panorama: detect, describe, match, ratio test, RANSAC, warp, blend.
:::
## Draw from memory
!fig canny | Canny: four steps.
!fig harris | The two eigenvalues.
!fig sift | 4 × 4 cells, 8 bins: 128 numbers.
!fig homography | When one H is valid.
!fig isp | RAW to JPEG.
!fig curves | Name the disease, then the cure.
!fig confusion | Rows: truth. Columns: prediction.
## Marks people lose
::: watch Check before you hand it in
Homography without the divide by $w$ · parameters without the +1 bias · gradient direction given as edge direction · averaging sRGB codes without going to light · precision and recall swapped · a design answer with stages but no reasons
:::

=== extra | exam | In the outline, not on Moodle: optical flow and segmentation | A short safety net | Course specification, weeks 13 and 14
The course outline lists **optical flow** (week 13) and **segmentation** (week 14), but no lecture for them is on Moodle. This page is general textbook knowledge, not your lecturer's slides. Check with your class whether they are in the exam.

## Optical flow
The apparent motion $(u,v)$ of each pixel between two frames.
::: rule Brightness constancy
$$I_xu+I_yv+I_t=0$$
One equation, two unknowns: the **aperture problem**. You see only the motion perpendicular to the edge.
:::
**Lucas-Kanade** assumes all pixels in a small window move together and solves least squares:
$$\begin{bmatrix}\sum I_x^2&\sum I_xI_y\\\sum I_xI_y&\sum I_y^2\end{bmatrix}\begin{bmatrix}u\\v\end{bmatrix}=-\begin{bmatrix}\sum I_xI_t\\\sum I_yI_t\end{bmatrix}$$
The left matrix is the **Harris matrix**, so flow is reliable exactly at corners. For large motion, use a **pyramid**: coarse to fine. OpenCV: `cv2.calcOpticalFlowPyrLK`.

**Background subtraction**: with a fixed camera, subtract a model of the empty scene and threshold the difference.

## Segmentation
Give every pixel a label. **Semantic**: one label per class. **Instance**: separates objects of one class.
- Thresholding (Otsu picks $T$ automatically), k-means on colour, region growing, watershed.
- **Graph cut**: pixels are nodes, similar neighbours have strong links. Cut the weakest links to separate object from background.
::: rule Scores
$$\text{IoU}=\frac{|A\cap B|}{|A\cup B|}\qquad\text{Dice}=\frac{2|A\cap B|}{|A|+|B|}=\frac{2\,\text{IoU}}{1+\text{IoU}}$$
:::
::: q Quick check
A predicted mask has 80 px, the true mask 100 px, and they share 60 px. IoU and Dice?
---
1. Union $=80+100-60=120$, IoU $=60/120=0.50$
2. Dice $=120/180=0.67$
:::
